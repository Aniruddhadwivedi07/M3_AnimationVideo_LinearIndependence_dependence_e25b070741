#!/usr/bin/env bash
# =============================================================
# render_final.sh — 1920×1080 60fps production render with Audio Sync
# Usage: ./render_final.sh [scene_file] [SceneName] [audio_file]
# =============================================================

set -euo pipefail

SCENE_FILE="${1:-scenes/scene_01_intro.py}"
SCENE_NAME="${2:-Scene01Intro}"
AUDIO_FILE="${3:-audio/scene_01.mp3}"

export PATH="/Library/TeX/texbin:/opt/homebrew/bin:$PATH"

echo "▶  Final render: 1920×1080 @ 60fps"
echo "   Scene: ${SCENE_NAME} in ${SCENE_FILE}"
echo ""

.venv/bin/manim -qh \
    "${SCENE_FILE}" "${SCENE_NAME}"

# Post-process: re-encode with hardware acceleration + quality tuning + audio muxing
SCENE_BASE=$(basename "${SCENE_FILE}" .py)
INPUT="media/videos/${SCENE_BASE}/1080p60/${SCENE_NAME}.mp4"
OUTPUT="media/videos/${SCENE_BASE}/1080p60/${SCENE_NAME}_final.mp4"

if [ -f "${INPUT}" ]; then
    echo ""
    echo "▶  Re-encoding for maximum quality (h264_videotoolbox + aac)..."
    
    # Check audio source
    AUDIO_SRC=""
    if [ -f "${AUDIO_FILE}" ]; then
        AUDIO_SRC="${AUDIO_FILE}"
    elif [ -f "../${AUDIO_FILE}" ]; then
        AUDIO_SRC="../${AUDIO_FILE}"
    elif [ -f "media/audio/Scene_01.mp3" ]; then
        AUDIO_SRC="media/audio/Scene_01.mp3"
    fi

    if [ -n "${AUDIO_SRC}" ]; then
        echo "   Muxing audio from: ${AUDIO_SRC}"
        ffmpeg -y -i "${INPUT}" -i "${AUDIO_SRC}" \
            -c:v h264_videotoolbox \
            -b:v 20M \
            -profile:v high \
            -level 4.2 \
            -pix_fmt yuv420p \
            -c:a aac -b:a 256k \
            -shortest \
            -movflags +faststart \
            -color_primaries bt709 \
            -color_trc bt709 \
            -colorspace bt709 \
            "${OUTPUT}" 2>&1 | grep -E "frame=|fps=|time=|error|Error" || true
    else
        ffmpeg -y -i "${INPUT}" \
            -c:v h264_videotoolbox \
            -b:v 20M \
            -profile:v high \
            -level 4.2 \
            -pix_fmt yuv420p \
            -movflags +faststart \
            -color_primaries bt709 \
            -color_trc bt709 \
            -colorspace bt709 \
            "${OUTPUT}" 2>&1 | grep -E "frame=|fps=|time=|error|Error" || true
    fi

    SIZE=$(du -sh "${OUTPUT}" | cut -f1)
    echo ""
    echo "✅  Final render ready: ${OUTPUT} (${SIZE})"
    echo ""
    ffprobe -v quiet \
        -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,duration \
        -of default=noprint_wrappers=1 "${OUTPUT}"
fi
