/* Sends a contact form enquiry to Gallant's inbox through Gallant's own mail server.
   Settings live in Vercel (Project, Settings, Environment Variables), never in this file:
   SMTP_HOST, SMTP_USER, SMTP_PASS, and optionally SMTP_PORT (465) and MAIL_TO (SMTP_USER). */
const nodemailer = require('nodemailer');

const FIELDS = [
  ['name', 'Name', 120], ['organisation', 'Organisation', 160], ['email', 'Email', 200], ['phone', 'Phone', 60],
  ['service', 'Planning', 120], ['budget', 'Budget', 60], ['date', 'Event date', 40], ['message', 'Message', 6000]
];
const HOSTS = /^https:\/\/((www\.)?gallant-group\.com|[a-z0-9-]+\.vercel\.app)$/;
const EMAIL = /^[^\s@<>(),;:"\\]+@[^\s@<>(),;:"\\]+\.[^\s@<>(),;:"\\]{2,}$/;
const seen = new Map();

/* at most five enquiries per visitor in ten minutes, per running copy of this function */
function tooMany(ip) {
  const now = Date.now(), list = (seen.get(ip) || []).filter((t) => now - t < 600000);
  list.push(now); seen.set(ip, list);
  if (seen.size > 5000) seen.clear();
  return list.length > 5;
}

module.exports = async function handler(req, res) {
  const plain = String(req.headers['content-type'] || '').includes('application/x-www-form-urlencoded');
  const answer = (code, body) => {
    res.setHeader('Cache-Control', 'no-store');
    if (plain) { res.statusCode = 303; res.setHeader('Location', body.success ? '/contact/?sent=1#form-success' : '/contact/?sent=0#form-failed'); return res.end(); }
    return res.status(code).json(body);
  };
  if (req.method !== 'POST') { res.setHeader('Allow', 'POST'); return res.status(405).json({ success: false, message: 'post only' }); }
  if (req.headers.origin && !HOSTS.test(req.headers.origin)) return answer(403, { success: false, message: 'wrong origin' });

  let body;
  try { body = typeof req.body === 'string' ? JSON.parse(req.body) : req.body; } catch (e) { body = null; }
  if (!body || typeof body !== 'object') return answer(400, { success: false, message: 'unreadable' });
  if (body._honey) return answer(200, { success: true }); // a bot filled the hidden box: say nothing, send nothing

  const d = {};
  for (const [key, , max] of FIELDS) {
    const v = typeof body[key] === 'string' ? body[key].trim() : '';
    d[key] = (key === 'message' ? v : v.replace(/[\r\n\t]+/g, ' ')).slice(0, max);
  }
  if (!d.name || !d.message || !d.service || !EMAIL.test(d.email) || !body.consent) return answer(422, { success: false, message: 'missing details' });
  if (tooMany(String(req.headers['x-forwarded-for'] || 'unknown').split(',')[0])) return answer(429, { success: false, message: 'too many' });

  const { SMTP_HOST, SMTP_USER, SMTP_PASS } = process.env, port = Number(process.env.SMTP_PORT || 465);
  if (!SMTP_HOST || !SMTP_USER || !SMTP_PASS) { console.error('enquiry: mail settings missing'); return answer(503, { success: false, message: 'not set up' }); }

  try {
    const post = nodemailer.createTransport({
      host: SMTP_HOST, port, secure: port === 465, requireTLS: port !== 465 && process.env.SMTP_TEST !== '1',
      auth: { user: SMTP_USER, pass: SMTP_PASS }, connectionTimeout: 7000, greetingTimeout: 7000, socketTimeout: 9000
    });
    await post.sendMail({
      from: { name: 'Gallant website', address: SMTP_USER },
      to: process.env.MAIL_TO || SMTP_USER,
      replyTo: { name: d.name, address: d.email },
      subject: 'Website enquiry: ' + d.service + ', ' + (d.organisation || d.name),
      text: FIELDS.filter(([k]) => d[k]).map(([k, label]) => (k === 'message' ? '\n' + label + ':\n' : label + ': ') + d[k]).join('\n') + '\n\nReply to this email to answer ' + d.name + ' directly.\n'
    });
    return answer(200, { success: true });
  } catch (e) {
    console.error('enquiry: mail server refused', e.code || '', e.responseCode || ''); // the reason only, never what the visitor wrote
    return answer(502, { success: false, message: 'mail server' });
  }
};
