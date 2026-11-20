#!/usr/bin/env bash
# =============================================================
# render_preview.sh — 720p 30fps preview render with Audio Sync
# Usage: ./render_preview.sh [scene_file] [SceneName] [audio_file]
# =============================================================

set -euo pipefail

SCENE_FILE="${1:-scenes/scene_01_intro.py}"
SCENE_NAME="${2:-Scene01Intro}"
AUDIO_FILE="${3:-audio/scene_01.mp3}"

export PATH="/Library/TeX/texbin:/opt/homebrew/bin:$PATH"

echo "▶  Preview render: 1280×720 @ 30fps"
echo "   Scene: ${SCENE_NAME} in ${SCENE_FILE}"
echo ""

.venv/bin/manim -qm \
    --disable_caching \
    "${SCENE_FILE}" "${SCENE_NAME}"

# Post-process: re-encode with hardware acceleration + audio muxing
SCENE_BASE=$(basename "${SCENE_FILE}" .py)
INPUT="media/videos/${SCENE_BASE}/720p30/${SCENE_NAME}.mp4"
OUTPUT="media/videos/${SCENE_BASE}/720p30/${SCENE_NAME}_preview.mp4"

if [ -f "${INPUT}" ]; then
    echo ""
    echo "▶  Re-encoding with audio (h264_videotoolbox + aac)..."
    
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
            -b:v 8M \
            -profile:v high \
            -pix_fmt yuv420p \
            -c:a aac -b:a 192k \
            -shortest \
            -movflags +faststart \
            "${OUTPUT}" 2>&1 | grep -E "frame=|fps=|time=|error|Error" || true
    else
        ffmpeg -y -i "${INPUT}" \
            -c:v h264_videotoolbox \
            -b:v 8M \
            -profile:v high \
            -pix_fmt yuv420p \
            -movflags +faststart \
            "${OUTPUT}" 2>&1 | grep -E "frame=|fps=|time=|error|Error" || true
    fi

    SIZE=$(du -sh "${OUTPUT}" | cut -f1)
    echo ""
    echo "✅  Preview ready: ${OUTPUT} (${SIZE})"
    echo ""
    ffprobe -v quiet \
        -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,duration \
        -of default=noprint_wrappers=1 "${OUTPUT}"
fi
