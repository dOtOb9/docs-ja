# PostGISワークショップの学習用イメージ
# 初回起動時に nyc データベースを作り、ワークショップのデータを復元する
FROM debian:bookworm-slim AS data
RUN apt-get update \
  && apt-get install -y --no-install-recommends ca-certificates curl unzip
RUN curl -fsSL --retry 3 -o /tmp/workshop.zip \
      https://s3.amazonaws.com/s3.cleverelephant.ca/postgis-workshop-2020.zip \
  && curl -fsSL --retry 3 -o /tmp/raster.zip \
      https://postgis.net/stuff/workshop-data/postgis_raster_workshop.zip \
  && mkdir -p /data/raster \
  && unzip -q /tmp/workshop.zip -d /data \
  && unzip -q /tmp/raster.zip -d /data/raster \
  && test -n "$(find /data -name nyc_data.backup)" \
  && chmod -R a+rX /data

FROM postgis/postgis:17-3.5
# 「空間データのロード」の章で使う shp2pgsql、raster2pgsql、ogr2ogr
# bullseye用のパッケージは apt.postgresql.org から削除されたので、アーカイブから取得する
RUN sed -i -E "s#https?://apt\\.postgresql\\.org/pub/repos/apt/? bullseye-pgdg#http://apt-archive.postgresql.org/pub/repos/apt bullseye-pgdg-archive#" /etc/apt/sources.list.d/*.list \
  && apt-get update \
  && apt-get install -y --no-install-recommends postgis gdal-bin \
  && rm -rf /var/lib/apt/lists/*
COPY --from=data /data /data
COPY initdb/20-workshop.sh /docker-entrypoint-initdb.d/20-workshop.sh
ENV POSTGRES_PASSWORD=postgres
