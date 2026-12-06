"""Render the README film, poster and loops from captured frames and one timeline.

Requires Pillow, NumPy and a full FFmpeg build with libx264 and AAC.
Usage: python tools/render-readme-media.py --ffmpeg PATH_TO_FFMPEG
Edit captions, zoom areas and click times in demo/readme-media/frames/timeline.json.
"""

import argparse
from functools import cache
import json
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / "demo" / "readme-media"
CAPTION_FONT = MEDIA / "fonts" / "NotoSansSC-Variable.ttf"
WIDTH, HEIGHT = 1280, 720
VIDEO_FPS = 60
RHYTHM_HZ = 48_000
NAVY = "#081B29"
MATTE = "#0D2637"
BORDER = "#305064"
WHITE = "#F0F4F4"
GRAY = "#A9C1CD"
TEAL = "#6BE6D2"
GOLD = "#FFCB75"
BLACK = "#0A1521"


@cache
def font(size, style):
    face = ImageFont.truetype(str(CAPTION_FONT), size)
    face.set_variation_by_axes([700 if style == "bold" else 400])
    return face


@cache
def screenshot(file):
    with Image.open(file) as image:
        return image.convert("RGB")


def ease(value):
    value = max(0, min(1, value))
    return value * value * (3 - 2 * value)


class Frame:
    def __init__(self, width, image=None):
        self.scale = width / WIDTH
        self.image = image or Image.new("RGB", (width, round(HEIGHT * self.scale)), NAVY)
        self.draw = ImageDraw.Draw(self.image)

    def xy(self, coords):
        return tuple(round(x * self.scale) for x in coords)

    def text(self, point, text, size, color=WHITE, style="normal", anchor="lt"):
        self.draw.text(self.xy(point), text, fill=color, font=font(round(size * self.scale), style),
                       anchor=anchor)

    def box(self, rect, fill=None, outline=None, radius=0, width=1):
        self.draw.rounded_rectangle(self.xy(rect), radius=round(radius * self.scale),
                                    fill=fill, outline=outline, width=max(1, round(width * self.scale)))

    def line(self, points, color, width=1):
        self.draw.line([self.xy(point) for point in points], fill=color,
                       width=max(1, round(width * self.scale)), joint="curve")

    def dot(self, x, y, radius, fill=None, outline=None, width=2):
        self.draw.ellipse(self.xy((x-radius, y-radius, x+radius, y+radius)),
                          fill=fill, outline=outline, width=max(1, round(width*self.scale)))

    def polygon(self, points, fill, outline=None):
        self.draw.polygon([self.xy(point) for point in points], fill=fill, outline=outline,
                          width=max(1, round(self.scale)))


def contain(crop, viewport):
    left, top, right, bottom = viewport
    x0, y0, x1, y1 = crop
    scale = min((right-left)/(x1-x0), (bottom-top)/(y1-y0))
    width = scale * (x1-x0)
    height = scale * (y1-y0)
    x = (left+right-width) / 2
    y = (top+bottom-height) / 2
    return x, y, x+width, y+height


def interpolate(first, second, amount):
    return tuple(a + (b-a) * amount for a, b in zip(first, second))


def add_image(frame, image, crop, viewport):
    normalized = tuple(value * size for value, size in zip(crop, image.size * 2))
    destination = contain(normalized, viewport)
    x0, y0, x1, y1 = frame.xy(destination)
    resized = image.transform((x1-x0, y1-y0), Image.Transform.EXTENT, normalized,
                              resample=Image.Resampling.BICUBIC)
    frame.box((destination[0]-2, destination[1]-2, destination[2]+2, destination[3]+2),
              BLACK, BORDER, 4)
    frame.image.paste(resized, (x0, y0))
    return destination


def screen_point(point, crop, destination):
    x, y = point
    left, top, right, bottom = crop
    x0, y0, x1, y1 = destination
    return x0 + (x-left)/(right-left)*(x1-x0), y0 + (y-top)/(bottom-top)*(y1-y0)


def stage_header(frame, chapter, verified):
    frame.text((42, 27), "PatentMarker", 22, TEAL)
    frame.text((1238, 27), chapter, 20, GRAY, anchor="rt")
    frame.line([(40, 63), (1240, 63)], BORDER)
    if verified:
        frame.dot(42, 660, 3, TEAL)
        frame.text((55, 650), verified, 16, GRAY)


def wrap_text(frame, text, limit, size, style="normal"):
    result, line = [], ""
    typeface = font(round(size*frame.scale), style)
    groups = []
    for symbol in text:
        if groups and (symbol in "，。、！？；：）】》」』" or groups[-1][-1] in "（【《「『"):
            groups[-1] += symbol
        else:
            groups.append(symbol)
    for group in groups:
        if line and typeface.getlength(line + group) > limit*frame.scale:
            result.append(line)
            line = group
        else:
            line += group
    result.append(line)
    return result


def screen_base(shot, chapter, width, crop, frames_dir):
    frame = Frame(width)
    stage_header(frame, chapter, shot.get("source", "实机画面"))
    image = screenshot(frames_dir / shot["file"])
    detail_crop = shot.get("detail_crop")
    if shot.get("side"):
        viewport = (440, 88, 1238, 523 if detail_crop else 620)
        frame.box((40, 110, 390, 571), MATTE, BORDER, 14)
        frame.line([(67, 157), (119, 157)], TEAL, 3)
        for index, line in enumerate(wrap_text(frame, shot["title"], 297, 39, "bold")):
            frame.text((67, 180 + 52*index), line, 39, WHITE, "bold")
        for index, line in enumerate(wrap_text(frame, shot["text"], 297, 25)):
            frame.text((67, 305 + 38*index), line, 25, GRAY)
    else:
        viewport = (40, 81, 1240, 585)
        frame.text((42, 602), shot["title"], 33, WHITE, "bold")
        frame.text((1238, 612), shot["text"], 24, GRAY, anchor="rt")
    destination = add_image(frame, image, crop, viewport)
    if detail_crop:
        add_image(frame, image, tuple(detail_crop), (440, 537, 1238, 639))
    return frame.image, destination


def signal(frame, x, y, label, phase):
    radius = 12 + 31 * ease(phase)
    frame.dot(x, y, radius, outline=GOLD, width=max(2, 4 - int(phase*3)))
    if phase < 0.58:
        frame.dot(x, y, 5, GOLD, BLACK, width=1)
    if label:
        label_x = min(1105, max(44, x + 22))
        label_y = max(75, y - 51)
        label_right = label_x + len(label) * 22 + 22
        frame.box((label_x, label_y, label_right, label_y + 34), BLACK, GOLD, 7)
        frame.text((label_x + 10, label_y + 6), label, 20, GOLD, "bold")


def draw_cursor(frame, point):
    x, y = point
    outline = [(0,0), (0,26), (6,20), (12,32), (18,29), (12,18), (21,18)]
    frame.polygon([(x+px+1, y+py+2) for px, py in outline], BLACK)
    frame.polygon([(x+px, y+py) for px, py in outline], WHITE, BLACK)


def overlays(frame, shot, elapsed, crop, destination):
    point_list = shot.get("clicks", [])
    if shot.get("trace"):
        completed = [screen_point(event["at"], crop, destination)
                     for event in point_list if elapsed >= event["time"]]
        if len(completed) > 1:
            frame.line(completed, TEAL, 3)
        for number, (x, y) in enumerate(completed, 1):
            frame.dot(x, y, 5, TEAL, BLACK, width=1)
            frame.dot(x, y + 26, 13, MATTE, TEAL)
            frame.text((x, y + 26), str(number), 15, TEAL, anchor="mm")

    if point_list:
        first = point_list[0]
        position = shot.get("pointer_from", [first["at"][0]-0.09, first["at"][1]+0.04])
        previous = 0.0
        for event in point_list:
            time, target = event["time"], event["at"]
            if elapsed < time:
                start = max(previous, time - 0.9)
                position = interpolate(position, target, ease((elapsed-start)/(time-start)))
                break
            position, previous = target, time
            flashes = 2 if event.get("double") else 1
            for i in range(flashes):
                age = elapsed - time - i * 0.18
                if 0 <= age < 0.72:
                    x, y = screen_point(target, crop, destination)
                    signal(frame, x, y, event.get("label", ""), age / 0.72)
        if crop[0] <= position[0] <= crop[2] and crop[1] <= position[1] <= crop[3]:
            draw_cursor(frame, screen_point(position, crop, destination))
    for event in shot.get("keys", []):
        if 0 <= elapsed - event["time"] <= 1.18:
            label = event["label"]
            x = 1095 - len(label) * 12
            frame.box((x, 91, 1223, 138), BLACK, TEAL, 8)
            frame.text((1210, 102), label, 25, TEAL, anchor="rt")


def readme_card(shot, chapter, elapsed, width, backdrop=None):
    frame = Frame(width)
    stage_header(frame, chapter, "")
    intro = shot["kind"] == "intro"
    frame.text((63, 139), "专利附图标注工具" if intro else "PatentMarker", 23, TEAL)
    for index, line in enumerate(shot["title"]):
        visibility = ease((elapsed - 0.17 * index) / 0.55)
        pos = (60, 207+index*90 + 18*(1-visibility))
        frame.text(pos, line, 65, WHITE if index == 0 else TEAL, "bold")
    for i, line in enumerate(shot["text"]):
        frame.text((63, 414 + i*41), line, 28, GRAY)
    if backdrop:
        add_image(frame, backdrop, tuple(shot.get("crop", [0, 0, 1, 1])), (640, 114, 1230, 593))
    else:
        for i, (app, details) in enumerate(shot["routes"]):
            reveal = ease((elapsed - 0.21 - i*0.26) / 0.55)
            if reveal == 0:
                continue
            y = 139+i*148 + 23*(1-reveal)
            frame.box((638, y, 1222, y+119), MATTE, BORDER, 12)
            frame.text((666, y+23), app, 30, TEAL)
            frame.text((666, y+70), details, 24, WHITE)
    frame.line([(42, 626), (1238, 626)], BORDER)
    frame.text((42, 652), shot["footer"], 22, GRAY)
    if backdrop and shot.get("source"):
        frame.text((1238, 656), shot["source"], 16, GRAY, anchor="rt")
    return frame


class Timeline:
    def __init__(self, file):
        self.frames_dir = file.parent
        self.chapters = json.loads(file.read_text(encoding="utf-8"))["chapters"]
        self.stills = {}
        for chapter in self.chapters:
            for shot in chapter["shots"]:
                if "file" in shot:
                    assert (self.frames_dir / shot["file"]).is_file(), shot["file"]
                assert shot["duration"] > 0
                for crop in (shot[key] for key in ("crop", "from_crop", "detail_crop") if key in shot):
                    x0, y0, x1, y1 = crop
                    assert 0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1
                if "detail_crop" in shot:
                    assert shot.get("side"), shot["file"]
                assert shot.get("clicks", []) == sorted(shot.get("clicks", []), key=lambda cue: cue["time"])
                for event in shot.get("clicks", []) + shot.get("keys", []):
                    assert 0 < event["time"] < shot["duration"]
        self.duration = sum(shot["duration"] for c in self.chapters for shot in c["shots"])

    def render(self, chapter, shot, width, elapsed, progress):
        if shot.get("kind"):
            backdrop = screenshot(self.frames_dir / shot["file"]) if "file" in shot else None
            frame = readme_card(shot, chapter["tag"], elapsed, width, backdrop)
        else:
            final = tuple(shot.get("crop", [0, 0, 1, 1]))
            first = tuple(shot.get("from_crop", final))
            convergence = ease((elapsed - 0.08) / 0.84)
            crop = interpolate(first, final, convergence)
            key = id(shot), width
            if convergence == 1 or first == final:
                if key not in self.stills:
                    self.stills[key] = screen_base(shot, chapter["tag"], width, crop, self.frames_dir)
                still, destination = self.stills[key]
            else:
                still, destination = screen_base(shot, chapter["tag"], width, crop, self.frames_dir)
            frame = Frame(width, still.copy())
            overlays(frame, shot, elapsed, crop, destination)
        frame.line([(42, 695), (1238, 695)], BORDER, 2)
        frame.line([(42, 695), (42 + min(progress, 1)*1196, 695)], TEAL, 3)
        return frame.image

    def frames(self, width, fps, chapters=None, loops=False):
        chapters = chapters or self.chapters
        cuts = [(chapter, shot, shot.get("loop_seconds", shot["duration"]) if loops else shot["duration"])
                for chapter in chapters for shot in chapter["shots"] if not loops or shot.get("loop", True)]
        total = sum(round(length * fps) for _, _, length in cuts)
        written = 0
        for chapter, shot, length in cuts:
            for i in range(round(length*fps)):
                yield self.render(chapter, shot, width, i/fps, (written+1)/total)
                written += 1


def mix_cue(mix, at, length, frequencies, volume, pan=0.0, decay=4.0):
    start = round(at * RHYTHM_HZ)
    count = min(round(length * RHYTHM_HZ), len(mix)-start)
    if count <= 0:
        return
    t = np.arange(count) / RHYTHM_HZ
    attack = 0.004 if decay >= 7 else 0.012
    envelope = np.minimum(t / attack, 1) * np.exp(-decay * t / length)
    envelope *= np.minimum((length-t) / 0.036, 1)
    value = sum(np.sin(math.tau*f*t) / (i+1) for i, f in enumerate(frequencies))
    sound = envelope * value * volume
    mix[start:start+count, 0] += sound * (1-pan*0.38)
    mix[start:start+count, 1] += sound * (1+pan*0.38)


def soundtrack(timeline, path):
    samples = round(timeline.duration * RHYTHM_HZ)
    audio = np.zeros((samples, 2), dtype=np.float32)
    harmony = [(130.81, 164.81, 196.), (110., 130.81, 164.81),
               (87.31, 130.81, 174.61), (98., 146.83, 196.)]
    for pulse in range(math.ceil(timeline.duration / 0.76)):
        at = pulse * 0.76
        chord = harmony[(pulse // 4) % len(harmony)]
        if pulse % 4 == 0:
            mix_cue(audio, at, 2.95, (chord[0] / 2, chord[0]), 0.035, -0.25, 1.9)
        note = chord[pulse % 3] * (1 if pulse % 4 == 0 else 2)
        mix_cue(audio, at, 1.35, (note, 2 * note, 3 * note), 0.026,
                0.45 if pulse % 2 else -0.4, 3.6)
    offset = 0.0
    for chapter in timeline.chapters:
        mix_cue(audio, offset + 0.08, 0.7, (392, 523.25, 783.99), 0.07, decay=4.6)
        for shot in chapter["shots"]:
            for cue in shot.get("keys", []):
                mix_cue(audio, offset+cue["time"], 0.12, (190, 660, 1160), 0.12, -0.25, 7.5)
            for cue in shot.get("clicks", []):
                for repeat in range(2 if cue.get("double") else 1):
                    click = offset+cue["time"]+0.18*repeat
                    pan = (cue["at"][0]-0.5)*1.35
                    mix_cue(audio, click, 0.15, (420, 1100, 2350), 0.17, pan, 8.5)
            if "confirm" in shot:
                at = offset + shot["confirm"]
                mix_cue(audio, at, 0.55, (523.25, 1046.5), 0.1, -0.3)
                mix_cue(audio, at + 0.13, 0.68, (659.25, 1318.5), 0.085, 0.3)
            offset += shot["duration"]
    fade = np.minimum(1, np.arange(samples, dtype=np.float32) / (RHYTHM_HZ * 0.45))
    fade *= np.minimum(1, np.arange(samples, 0, -1, dtype=np.float32) / (RHYTHM_HZ * 1.45))
    audio *= fade[:, None]
    peak = np.abs(audio).max()
    assert 0.02 < peak < 0.95
    audio *= 0.64 / peak
    with wave.open(str(path), "wb") as output:
        output.setparams((2, 2, RHYTHM_HZ, 0, "NONE", "not compressed"))
        output.writeframes((audio*32767).astype("<i2").tobytes())


def encode(ffmpeg, width, fps, frames, output, options):
    command = [ffmpeg, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", f"{width}x{round(HEIGHT*width/WIDTH)}", "-r", str(fps), "-i", "-"]
    command += options + [str(output)]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        try:
            for frame in frames:
                encoder.stdin.write(frame.tobytes())
        finally:
            encoder.stdin.close()
        if encoder.wait() != 0:
            raise RuntimeError(f"FFmpeg could not encode {output.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeline", type=Path, default=MEDIA / "frames" / "timeline.json")
    parser.add_argument("--output", type=Path, default=MEDIA)
    parser.add_argument("--ffmpeg", default=shutil.which("ffmpeg"))
    args = parser.parse_args()
    if not args.ffmpeg:
        parser.error("Supply --ffmpeg with a full FFmpeg executable.")
    timeline = Timeline(args.timeline)
    args.output.mkdir(parents=True, exist_ok=True)
    first = timeline.chapters[0]
    poster = timeline.render(first, first["shots"][0], 1280, 2.2, 0.03)
    poster.save(args.output / "video-cover.png", optimize=True)
    with tempfile.TemporaryDirectory(prefix="patentmarker-readme-") as scratch:
        audio = Path(scratch) / "soundtrack.wav"
        soundtrack(timeline, audio)
        video = args.output / "patentmarker-overview.mp4"
        options = ["-i", str(audio), "-map", "0:v:0", "-map", "1:a:0",
                   "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p",
                   "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest"]
        print(f"Rendering {timeline.duration:.1f} s, 1080p at {VIDEO_FPS} fps, with sound", flush=True)
        encode(args.ffmpeg, 1920, VIDEO_FPS, timeline.frames(1920, VIDEO_FPS), video, options)
    for chapter in timeline.chapters:
        if "gif" not in chapter:
            continue
        output = args.output / chapter["gif"]
        options = ["-filter_complex",
                   "split[a][b];[a]palettegen=max_colors=192[p];[b][p]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle",
                   "-loop", "0"]
        encode(args.ffmpeg, 896, 12.5, timeline.frames(896, 12.5, [chapter], loops=True), output, options)
        print(f"Rendered {output.name}", flush=True)


if __name__ == "__main__":
    main()
