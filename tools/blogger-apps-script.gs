/**
 * 맨발의농부 허브버킷 구글 블로그 연결 (Google Apps Script)
 * - Claude가 이 웹 앱 주소로 글(제목·HTML·라벨)을 보내면 구글 블로그에 "임시 글"로 저장합니다.
 * - 게시(공개)는 사장님이 "게시해 줘"라고 한 글만 합니다 (action: publish).
 * - 이 블로그(BLOG_URL) 말고 다른 블로그에는 쓰지 않습니다.
 */
const BLOG_URL = 'https://herbbucket.blogspot.com/';

function api_(method, path, payload) {
  const res = UrlFetchApp.fetch('https://www.googleapis.com/blogger/v3' + path, {
    method: method,
    contentType: 'application/json',
    headers: { Authorization: 'Bearer ' + ScriptApp.getOAuthToken() },
    payload: payload ? JSON.stringify(payload) : undefined,
    muteHttpExceptions: true,
  });
  return JSON.parse(res.getContentText() || '{}');
}

function blogId_() {
  return api_('get', '/blogs/byurl?url=' + encodeURIComponent(BLOG_URL)).id;
}

function doPost(e) {
  let out;
  try {
    const d = JSON.parse(e.postData.contents);
    const id = blogId_();
    const body = { title: d.title, content: d.html, labels: d.labels || [] };
    let post;
    if (d.action === 'list') {
      // 글 목록(임시·게시) 보기
      const r = api_('get', '/blogs/' + id + '/posts?status=draft&status=live&fetchBodies=false&maxResults=100');
      const items = (r.items || []).map(function (p) { return { postId: p.id, title: p.title, status: p.status }; });
      return ContentService.createTextOutput(JSON.stringify({ ok: true, items: items, error: r.error })).setMimeType(ContentService.MimeType.JSON);
    }
    if (d.action === 'publish') {
      // 사장님이 '게시해 달라'고 한 임시 글만 게시
      post = api_('post', '/blogs/' + id + '/posts/' + d.postId + '/publish');
    } else if (d.postId) {
      // 이미 있는 임시 글 고치기
      post = api_('patch', '/blogs/' + id + '/posts/' + d.postId, body);
    } else {
      // 새 임시 글 만들기
      post = api_('post', '/blogs/' + id + '/posts?isDraft=true', body);
    }
    out = { ok: !!post.id, postId: post.id, status: post.status, error: post.error };
  } catch (err) {
    out = { ok: false, error: String(err) };
  }
  return ContentService.createTextOutput(JSON.stringify(out)).setMimeType(ContentService.MimeType.JSON);
}

/** 처음 한 번 실행해서 권한을 허용하는 용도 (블로그 ID가 로그에 나오면 성공) */
function test() {
  Logger.log('블로그 ID: ' + blogId_());
}
