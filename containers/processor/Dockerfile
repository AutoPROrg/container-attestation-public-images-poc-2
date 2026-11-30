FROM alpine:3.24@sha256:f59abe656b692d901e184be3445e084786602108599d2a51d229c0f5a48c71bf

ARG BUILD_ID=local

RUN addgroup -S poc \
    && adduser -S -G poc poc \
    && printf '%s\n' "public-test-processor" "Build: ${BUILD_ID}" > /image-info.txt \
    && chown poc:poc /image-info.txt

USER poc
CMD ["cat", "/image-info.txt"]
