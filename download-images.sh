#!/bin/bash
# 원본 사이트 원본 이미지를 img-original/ 폴더로 내려받습니다. 사이트 폴더에서 실행: bash download-images.sh
cd "$(dirname "$0")" && mkdir -p img-original
for f in \
  6abca7b8f2f1c_1920.png \
  6abcb4f154d7c_1920.jpeg \
  6abcb69105d37_1920.png \
  6abcb77023265_1920.png \
  6abcca2a923cc_1920.jpeg \
  6abcd3fc5c717_1920.png \
  6abd365178402_1920.png \
  6abd3c8378b89_1920.png \
  6abd40bf59549_1920.png \
  6abd4315891d5_800.png \
  6abf6f7e33587_1920.jpeg \
  6abf6fc56a1ab_1920.jpeg \
  6abf6fe5103d4_1920.jpeg \
  6abf7bf4c9dfd_1920.png \
  6ac34716d693b_1920.png \
  6ac348f458d8c_1920.png \
  6ac353ae621e2_1920.jpeg \
  6ac35e8b2ff92_1920.png \
  6ac35f7aef215_1920.png \
  6ac361deb0b90_1920.png \
  6ac378b77a3a7_1920.png \
  6ac37c66cc13e_1920.png \
  6ac37c6fbab60_1920.png \
  6ac37c76d707e_1920.png \
  6ac37c7e51d9a_1920.png \
  6ac37c867c14e_1920.png \
  6ac37c8ce97d1_1920.png \
  6ac37c939135c_1920.png \
  6ac37c9a0db04_1920.png \
  6ac38d5799466_1920.png \
  6ac38d92651d5_1920.png \
  6ac38e91d1710_1920.png \
  6ac3907858295_1920.png \
  6ac39576581ee_1920.jpeg \
  6ac3976533709_1920.jpeg \
  6ac39ab6608e1_1920.jpeg \
  6ac3a54e17add_1920.png \
  6ac3a5efd7619_1920.png \
  6ac3a7fa4f85f_1920.png \
  6ac3a82f42eb3_1920.png \
  6ac3a970cd9dc_1920.png \
  6ac3aa4ff2840_1920.png \
  6ac3ab5adac73_1920.png \
  6ac3ac4916766_1920.png \
; do
  [ -s "img-original/$f" ] && continue
  curl -fsSL -o "img-original/$f" "https://cdn.quv.kr/vx49cj845%2Fup%2F$f" && echo "ok  $f" || echo "FAIL $f"
done
