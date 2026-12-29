def block(svg, next_url, subject):
    i='width:100%;box-sizing:border-box;padding:12px;border:1px solid #ccc;border-radius:6px;font-size:16px'
    L='display:block;margin:12px 0 4px;font-weight:600'
    return f'''<div class="sd-contact" style="max-width:760px;margin:0 auto;padding:10px 16px 70px;box-sizing:border-box;font-size:16px;line-height:1.6;color:#222">
  <h2 style="font-size:26px;margin:0 0 10px;text-align:center">스카이어닝 · 시스템 파고라 견적문의</h2>
  <p style="text-align:center;margin:0 0 30px;color:#555">방문 실측과 상담을 해 드려요. 최종 금액은 실측·상담 후 견적서로 안내합니다.</p>

  <h3 style="font-size:21px;margin:0 0 10px">1. 간단 실측 요령</h3>
  <img src="{svg}" alt="스카이어닝 기본형 간단 실측 요령: 가로(폭), 돌출(벽에서 앞쪽), 높이(바닥부터)" style="width:100%;height:auto;border-radius:10px;border:1px solid #e3e8ef">
  <ul style="margin:14px 0 10px;padding-left:20px">
    <li><b>① 가로(폭)</b>: 벽을 따라 설치하고 싶은 길이</li>
    <li><b>② 돌출</b>: 벽에서 앞으로 나오는 길이</li>
    <li><b>③ 높이</b>: 바닥에서 설치하고 싶은 위치까지</li>
  </ul>
  <p style="margin:0 0 6px;font-weight:600">이런 사진을 같이 보내 주시면 더 정확해요</p>
  <ul style="margin:0 0 34px;padding-left:20px">
    <li>설치할 곳 <b>전체가 나오게</b> 멀리서 한 장</li>
    <li>붙일 <b>벽(또는 처마)</b> 부분 가까이서 한 장</li>
    <li>줄자를 대고 찍은 사진 (있으면 좋아요)</li>
  </ul>

  <h3 id="photo" style="font-size:21px;margin:0 0 10px;scroll-margin-top:90px">2. 온라인 견적문의</h3>
  <div style="border:1px solid #ddd;border-radius:12px;padding:10px 8px;margin-bottom:12px">
    <iframe data-tally-src="https://tally.so/embed/q5BRlk?alignLeft=1&hideTitle=1&transparentBackground=1&dynamicHeight=1" src="https://tally.so/embed/q5BRlk?alignLeft=1&hideTitle=1&transparentBackground=1&dynamicHeight=1" loading="lazy" width="100%" height="1500" frameborder="0" marginheight="0" marginwidth="0" title="스카이어닝 견적문의" style="width:100%;min-height:900px;border:0"></iframe>
  </div>
  <p style="text-align:center;font-size:14px;color:#666;margin:0 0 40px">양식이 안 보이면 <a href="https://tally.so/r/q5BRlk" target="_blank" rel="noopener">여기를 눌러 견적문의</a> 해 주세요. 사진 5장·첨부파일 2개까지 올릴 수 있어요.</p>
  <script async src="https://tally.so/widgets/embed.js"></script>

  <h3 style="font-size:21px;margin:0 0 12px">3. 전화 · 카톡 · 메일로 바로 상담</h3>
  <div style="display:flex;flex-wrap:wrap;gap:12px">
    <a href="tel:16683034" style="flex:1 1 200px;display:block;text-align:center;background:#0b2a5b;color:#fff;padding:16px;border-radius:10px;font-size:18px;text-decoration:none">📞 1668-3034</a>
    <a href="http://pf.kakao.com/_CYgxmX/chat" target="_blank" rel="noopener" style="flex:1 1 200px;display:block;text-align:center;background:#fee500;color:#191919;padding:16px;border-radius:10px;font-size:18px;text-decoration:none">💬 카카오톡 상담</a>
    <a href="mailto:spaced-rok@naver.com" style="flex:1 1 200px;display:block;text-align:center;background:#555;color:#fff;padding:16px;border-radius:10px;font-size:16px;text-decoration:none">✉ spaced-rok@naver.com</a>
  </div>
</div>'''
