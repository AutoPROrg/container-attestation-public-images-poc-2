FROM alpine:3.22@sha256:49340b346798875b5592e5d420241f2f9cfba5f47e62ebb1446a1b34734e898f

ARG BUILD_ID=local

RUN addgroup -S poc \
    && adduser -S -G poc poc \
    && printf '%s\n' "public-test-scheduler" "Build: ${BUILD_ID}" > /image-info.txt \
    && chown poc:poc /image-info.txt

USER poc
CMD ["cat", "/image-info.txt"]
