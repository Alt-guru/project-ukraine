/* Pre-launch gate (Vercel Routing Middleware): the whole site asks for a username and password
   until the project launches. To open the site to everyone, delete this file and push.
   Only a SHA-256 hash of "user:password" is stored here, never the password itself. */
export const config = { matcher: '/:path*' };

const HASH = '4924b4afa71c33c16712a22a1944bcd817bf4e96bfba378c881b5df95192c6a0';

async function sha256(text) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

export default async function middleware(request) {
  const auth = request.headers.get('authorization') || '';
  if (auth.startsWith('Basic ')) {
    let pair = '';
    try { pair = atob(auth.slice(6)); } catch (e) { pair = ''; }
    if (pair && (await sha256(pair)) === HASH) {
      return new Response(null, { headers: { 'x-middleware-next': '1' } });
    }
  }
  return new Response('This site is not public yet.', {
    status: 401,
    headers: {
      'WWW-Authenticate': 'Basic realm="Yezret preview", charset="UTF-8"',
      'Content-Type': 'text/plain; charset=utf-8',
      'Cache-Control': 'no-store',
      'X-Robots-Tag': 'noindex, nofollow',
    },
  });
}
