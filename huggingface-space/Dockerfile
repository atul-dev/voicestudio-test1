# Free VoiceStudio backend on a Hugging Face Space (CPU basic: 2 vCPU, 16 GB RAM).
# Uses the official prebuilt image, so nothing is compiled here.
FROM ghcr.io/debpalash/voicestudio:stable

# Spaces run the container as user 1000 and expose port 7860.
ENV OMNIVOICE_DATA_DIR=/tmp/omnivoice_data \
    HF_HOME=/tmp/omnivoice_data/huggingface \
    OMNIVOICE_BIND_HOST=0.0.0.0 \
    OMNIVOICE_ALLOWED_ORIGINS=https://atul-dev.github.io
RUN mkdir -p /tmp/omnivoice_data && chmod 777 /tmp/omnivoice_data

EXPOSE 7860
CMD ["--port", "7860"]
