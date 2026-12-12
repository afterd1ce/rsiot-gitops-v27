FROM python:3.12-alpine
WORKDIR /app
COPY server.py .
LABEL org.bstu.course="RSIOT" \
      org.bstu.variant="27" \
      org.bstu.slug="230259-v27"
ENV PORT=8107
EXPOSE 8107
USER 65534:65534
CMD ["python", "server.py"]