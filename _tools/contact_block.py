def block(svg, next_url, subject):
    i='width:100%;box-sizing:border-box;padding:12px;border:1px solid #ccc;border-radius:6px;font-size:16px'
    L='display:block;margin:12px 0 4px;font-weight:600'
    return f'''<div class="sd-contact" style="max-width:760px;margin:0 auto;padding:10px 16px 70px;box-sizing:border-box;font-size:16px;line-height:1.6;color:#222">
  <h2 style="font-size:26px;margin:0 0 10px;text-align:center">스카이어닝 · 시스템 파고라 견적문의</h2>
  <p style="text-align:center;margin:0 0 30px;color:#555">방문 실측과 상담을 해 드려요. 최종 금액은 실측·상담 후 견적서로 안내합니다.</p>

  <h3 style="font-size:21px;margin:0 0 10px">1. 간단 실측 요령</h3>
  <img src="{svg}" alt="스카이어닝 견적용 간단 실측 요령: 가로(폭), 돌출(벽에서 앞쪽), 높이(바닥부터)" style="width:100%;height:auto;border-radius:10px;border:1px solid #e3e8ef">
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

  <h3 style="font-size:21px;margin:0 0 10px">2. 온라인 견적문의</h3>
  <form action="https://formsubmit.co/spaced-rok@naver.com" method="POST" enctype="multipart/form-data" style="border:1px solid #ddd;border-radius:12px;padding:22px 18px;margin-bottom:40px">
    <input type="hidden" name="_subject" value="{subject}">
    <input type="hidden" name="_template" value="table">
    <input type="hidden" name="_next" value="{next_url}">
    <input type="text" name="_honey" style="display:none">
    <label style="{L}">이름 *</label><input name="name" required style="{i}">
    <label style="{L}">연락처 *</label><input name="phone" type="tel" required placeholder="010-0000-0000" style="{i}">
    <label style="{L}">이메일</label><input name="email" type="email" style="{i}">
    <label style="{L}">설치 지역</label><input name="region" placeholder="예: 경기 시흥" style="{i}">
    <label style="{L}">제품</label><select name="product" style="{i}"><option>스카이어닝</option><option>시스템 파고라</option><option>외부 블라인드</option><option>기타/잘 모르겠어요</option></select>
    <label style="{L}">대략 크기 (가로 × 돌출 × 높이)</label><input name="size" placeholder="예: 5m × 3m × 2.7m" style="{i}">
    <label style="{L}">제목 *</label><input name="title" required style="{i}">
    <label style="{L}">문의 내용 *</label><textarea name="message" required rows="6" style="{i}"></textarea>
    <label style="{L}">사진 첨부 (선택, 1장)</label><input type="file" name="attachment" accept="image/*" style="font-size:15px">
    <p style="font-size:13px;color:#666;margin:16px 0 6px;line-height:1.6">[개인정보 수집·이용 동의] 수집 항목: 이름, 연락처, 이메일, 설치 지역 / 목적: 견적 상담 및 연락 / 보관: 상담 완료 후 1년 뒤 파기. 동의하지 않으실 수 있으며, 이 경우 전화(1668-3034)로 문의해 주세요.</p>
    <label style="font-size:15px"><input type="checkbox" required style="width:18px;height:18px;vertical-align:middle"> 개인정보 수집·이용에 동의합니다 *</label>
    <div style="text-align:center;margin-top:20px"><button type="submit" style="background:#0b2a5b;color:#fff;border:0;padding:15px 0;width:100%;max-width:360px;border-radius:8px;font-size:18px;cursor:pointer">견적문의 보내기</button></div>
  </form>

  <h3 style="font-size:21px;margin:0 0 12px">3. 전화 · 카톡 · 메일로 바로 상담</h3>
  <div style="display:flex;flex-wrap:wrap;gap:12px">
    <a href="tel:16683034" style="flex:1 1 200px;display:block;text-align:center;background:#0b2a5b;color:#fff;padding:16px;border-radius:10px;font-size:18px;text-decoration:none">📞 1668-3034</a>
    <a href="http://pf.kakao.com/_CYgxmX/chat" target="_blank" rel="noopener" style="flex:1 1 200px;display:block;text-align:center;background:#fee500;color:#191919;padding:16px;border-radius:10px;font-size:18px;text-decoration:none">💬 카카오톡 상담</a>
    <a href="mailto:spaced-rok@naver.com" style="flex:1 1 200px;display:block;text-align:center;background:#555;color:#fff;padding:16px;border-radius:10px;font-size:16px;text-decoration:none">✉ spaced-rok@naver.com</a>
  </div>
</div>'''
