FROM alpine:3.25@sha256:deacde40308b959536d03736c06b3d40e090189155a25fe244ec5c606cf9dc2e

ARG BUILD_ID=local

RUN addgroup -S poc \
    && adduser -S -G poc poc \
    && printf '%s\n' "public-test-processor" "Build: ${BUILD_ID}" > /image-info.txt \
    && chown poc:poc /image-info.txt

USER poc
CMD ["cat", "/image-info.txt"]
