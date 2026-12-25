// Vercel Edge Function — /api/careers-detail
// Serves a full HTML page for /careers/[slug] via a rewrite.
// Server-rendered so JobPosting JSON-LD is in the initial HTML
// (needed for Google Jobs indexing).

import { SHELL } from './_shell.js';

export const config = { runtime: 'edge' };

const SITE = 'https://www.onpointnexus.com';
const HIRING_EMAIL = 'hr@onpointsoft.com';

export default async function handler(req) {
  const url = new URL(req.url);
  const slug = (url.searchParams.get('slug') || '').replace(/[^a-z0-9-]/g, '').slice(0, 80);
  if (!slug) return notFound('Missing role.');

  // Fetch jobs.json from the same deployment (edge → static file).
  // Origin URL is inferred from the request host.
  const origin = url.origin;
  let jobsRes;
  try {
    jobsRes = await fetch(origin + '/jobs.json', { cache: 'no-store' });
  } catch (_) { return notFound('Could not load roles.'); }
  if (!jobsRes.ok) return notFound('Could not load roles.');

  const jobs = await jobsRes.json().catch(() => ({}));
  const role = (jobs.roles || []).find(r => r.slug === slug);
  if (!role) return notFound('Role not found.');
  if (role.status !== 'open') {
    return htmlResponse(renderClosed(role), 200);
  }

  return htmlResponse(renderRolePage(role), 200);
}

function htmlResponse(html, status) {
  return new Response(html, {
    status,
    headers: {
      'Content-Type': 'text/html; charset=utf-8',
      'Cache-Control': 'public, max-age=300, s-maxage=3600, stale-while-revalidate=86400',
      'X-Robots-Tag': 'index, follow'
    }
  });
}

function notFound(msg) {
  return new Response(renderShell('Role not found', `
    <section class="t" style="padding-bottom:40px"><div class="wrap"><div class="stack"><span class="label">Careers</span>
      <h1 class="h1" style="font-size:clamp(38px,4.6vw,60px)">${esc(msg)}</h1>
      <p class="lead">This role may have closed. You can see every open role on the careers page.</p>
      <div class="row"><a class="btn" href="/careers">See open roles</a></div>
    </div></div></section>
  `, ''), {
    status: 404,
    headers: {
      'Content-Type': 'text/html; charset=utf-8',
      'X-Robots-Tag': 'noindex, follow'
    }
  });
}

// ─── HTML rendering ─────────────────────────────────────────────
function esc(s){
  return String(s == null ? '' : s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}
function bullets(items) {
  return '<ul class="resp-bullets">' + (items || []).map(b => `<li>${esc(b)}</li>`).join('') + '</ul>';
}

function jobPostingSchema(role) {
  const url = SITE + '/careers/' + role.slug;
  const desc = [
    '<p>' + esc(role.summary) + '</p>',
    '<h3>What you\'ll do</h3>', bullets(role.responsibilities),
    '<h3>What we look for</h3>', bullets(role.requirements),
    role.niceToHave && role.niceToHave.length ? '<h3>Nice to have</h3>' + bullets(role.niceToHave) : '',
    role.benefits && role.benefits.length ? '<h3>What we offer</h3>' + bullets(role.benefits) : ''
  ].join('');
  const schema = {
    '@context': 'https://schema.org',
    '@type': 'JobPosting',
    'title': role.title,
    'description': desc,
    'datePosted': role.posted,
    'validThrough': role.closes || undefined,
    'employmentType': (role.type || '').toUpperCase().replace(/[^A-Z]/g, '_'),
    'hiringOrganization': {
      '@type': 'Organization',
      'name': 'OnPoint Nexus',
      'sameAs': SITE,
      'logo': SITE + '/logo-icon.png'
    },
    'jobLocation': {
      '@type': 'Place',
      'address': {
        '@type': 'PostalAddress',
        'addressLocality': 'Kolhapur',
        'addressRegion': 'Maharashtra',
        'addressCountry': 'IN'
      }
    },
    'baseSalary': {
      '@type': 'MonetaryAmount',
      'currency': 'INR',
      'value': { '@type': 'QuantitativeValue', 'unitText': 'YEAR' }
    },
    'directApply': true,
    'url': url,
    'identifier': {
      '@type': 'PropertyValue',
      'name': 'OnPoint Nexus',
      'value': role.slug
    }
  };
  Object.keys(schema).forEach(k => schema[k] === undefined && delete schema[k]);
  return JSON.stringify(schema);
}

function renderRolePage(role) {
  const url = SITE + '/careers/' + role.slug;
  const posDetail = role.positions > 1 ? role.positions + ' positions' : '1 position';
  const jsonLd = jobPostingSchema(role);
  const desc = esc(role.summary);

  return renderShell(
    `${role.title} — Careers | OnPoint Nexus`,
    innerRolePage(role, posDetail),
    `
      <link rel="canonical" href="${url}">
      <meta name="description" content="${desc}">
      <meta name="robots" content="index, follow">
      <meta property="og:type" content="website">
      <meta property="og:url" content="${url}">
      <meta property="og:title" content="${esc(role.title)} — Careers | OnPoint Nexus">
      <meta property="og:description" content="${desc}">
      <meta property="og:image" content="${SITE}/og-image.png">
      <script type="application/ld+json">${jsonLd}</script>
    `
  );
}

function renderClosed(role) {
  return renderShell(
    `${role.title} (closed) — Careers | OnPoint Nexus`,
    `
      <section class="t" style="padding-bottom:40px"><div class="wrap"><div class="stack"><span class="label">This role is closed</span>
        <h1 class="h1" style="font-size:clamp(38px,4.6vw,60px)">${esc(role.title)}</h1>
        <p class="lead">This position has been filled or is no longer accepting applications. See what else we're hiring for.</p>
        <div class="row"><a class="btn" href="/careers">See open roles</a></div>
      </div></div></section>
    `,
    `<meta name="robots" content="noindex, follow">`
  );
}

function innerRolePage(role, posDetail) {
  const block = (h, items) => items && items.length ? `<div><h2 class="h3">${h}</h2>${bullets(items)}</div>` : '';

  return `
  <section class="t" data-rail="The role"><div class="t-line" aria-hidden="true"><i></i></div><div class="t-node" aria-hidden="true"></div><div class="t-branch" aria-hidden="true"><i></i></div>
    <div class="wrap"><div class="stack"><span class="label"><a href="/careers" style="text-decoration:none">Careers</a> · ${esc(role.department)}</span>
      <div class="t-head" style="margin-top:-28px;max-width:900px"><h1 class="h1" style="font-size:clamp(36px,4.4vw,58px)">${esc(role.title)}</h1><p class="lead">${esc(role.summary)}</p></div>
      <div class="chips"><span class="chip dot">${esc(role.location)}</span><span class="chip dot">${esc(role.type)}</span><span class="chip dot">${esc(role.experience)}</span><span class="chip dot">${esc(posDetail)}</span><span class="chip dot">Salary: ${esc(role.salary)}</span></div>
      <div class="row"><a href="#apply" class="btn">Apply for this role</a><a class="tlink" href="/careers">All open roles</a></div>
    </div></div>
  </section>

  <section class="t alt" data-rail="What you'll do"><div class="t-line" aria-hidden="true"><i></i></div><div class="t-node" aria-hidden="true"></div><div class="t-branch" aria-hidden="true"><i></i></div>
    <div class="wrap"><div class="role-b">
      ${block("What you'll do", role.responsibilities)}
      ${block('What we look for', role.requirements)}
      ${block('Nice to have', role.niceToHave)}
      ${block('What we offer', role.benefits)}
    </div></div>
  </section>

  <section id="apply" class="t" data-rail="Apply"><div class="t-line" aria-hidden="true"><i></i></div><div class="t-node" aria-hidden="true"></div><div class="t-branch" aria-hidden="true"><i></i></div>
    <div class="wrap"><div class="stack" style="max-width:860px"><span class="label">Apply</span>
      <div class="t-head" style="margin-top:-28px"><h2 class="h2">Send us your application.</h2><p class="lead">One form, no login. Your resume goes straight to our hiring inbox.</p></div>

      <div id="formWrap">
        <form id="applyForm" class="apply" novalidate enctype="multipart/form-data">
          <input type="hidden" name="role_slug" value="${esc(role.slug)}">
          <input type="hidden" name="role_title" value="${esc(role.title)}">
          <!-- Honeypot: bots fill it, humans never see it -->
          <div style="position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden;" aria-hidden="true">
            <label>Do not fill: <input type="text" name="website" tabindex="-1" autocomplete="off"></label>
          </div>

          <div class="field">
            <label for="full_name">Full name</label>
            <input type="text" id="full_name" name="full_name" required autocomplete="name" placeholder="Your name">
          </div>

          <div class="g2">
            <div class="field">
              <label for="email">Email</label>
              <input type="email" id="email" name="email" required autocomplete="email" placeholder="you@example.com">
            </div>
            <div class="field">
              <label for="phone">Phone (with country code)</label>
              <input type="tel" id="phone" name="phone" required autocomplete="tel" placeholder="+91 98765 43210">
            </div>
          </div>

          <div class="field">
            <label for="linkedin">LinkedIn URL <span class="muted">(optional)</span></label>
            <input type="url" id="linkedin" name="linkedin" placeholder="https://linkedin.com/in/…">
          </div>

          <div class="field">
            <label for="resume">Resume (PDF, max 3&nbsp;MB)</label>
            <input type="file" id="resume" name="resume" accept="application/pdf,.pdf" required>
          </div>

          <div class="field">
            <label for="cover">Why do you want to work with us? <span class="muted">(optional, 2–4 sentences)</span></label>
            <textarea id="cover" name="cover" rows="4" placeholder="What excites you about this role at OnPoint?"></textarea>
          </div>

          <div class="field">
            <label for="source">How did you hear about this role?</label>
            <select id="source" name="source">
              <option value="">Select…</option>
              <option value="linkedin">LinkedIn</option>
              <option value="instagram">Instagram</option>
              <option value="referral">Referral</option>
              <option value="google">Google search</option>
              <option value="google-jobs">Google Jobs</option>
              <option value="other">Other</option>
            </select>
          </div>

          <button type="submit" class="btn" id="submitBtn">Submit application</button>
          <p class="small" id="formError" role="alert" style="display:none;color:#B3261E"></p>
        </form>
      </div>

      <div id="thankYou" class="prep" style="display:none;" role="status">
        <h2 class="h3">Application received.</h2>
        <p>Thanks for applying to <b>${esc(role.title)}</b>. We review every application ourselves.</p>
        <p>If your profile is a fit, we'll be in touch within 5 business days from ${HIRING_EMAIL}.</p>
      </div>
    </div></div>
  </section>

  <script>
  (function(){
    const form = document.getElementById('applyForm');
    const btn  = document.getElementById('submitBtn');
    const err  = document.getElementById('formError');
    if (!form) return;

    form.addEventListener('submit', async e => {
      e.preventDefault();
      err.style.display = 'none';
      const file = document.getElementById('resume').files[0];
      if (!file) { err.textContent = 'Please attach a PDF resume.'; err.style.display=''; return; }
      if (file.size > 3 * 1024 * 1024) { err.textContent = 'Resume is over 3 MB. Please compress and re-upload.'; err.style.display=''; return; }
      if (file.type !== 'application/pdf' && !file.name.toLowerCase().endsWith('.pdf')) {
        err.textContent = 'Please upload a PDF file.'; err.style.display=''; return;
      }

      btn.disabled = true;
      const orig = btn.innerHTML;
      btn.innerHTML = 'Uploading&hellip;';

      const fd = new FormData(form);
      try {
        const resp = await fetch('/api/apply', { method: 'POST', body: fd });
        const data = await resp.json().catch(() => ({}));
        if (!resp.ok) throw new Error(data.error || ('HTTP ' + resp.status));
        document.getElementById('formWrap').style.display = 'none';
        document.getElementById('thankYou').style.display = '';
        if (window.gtag) gtag('event', 'career_application_submit', {
          role_slug: '${esc(role.slug)}',
          role_title: '${esc(role.title)}'
        });
      } catch(er) {
        btn.disabled = false; btn.innerHTML = orig;
        err.textContent = 'Something went wrong. Please try again, or email ${HIRING_EMAIL} directly.';
        err.style.display = '';
        console.warn('Apply error', er);
      }
    });
  })();
  </script>
  `;
}

function renderShell(title, body, headExtras) {
  // Replacement functions, so that a "$" in the text is never read as a pattern.
  return SHELL
    .replace('@@HEAD@@', () => `<title>${esc(title)}</title>${headExtras || ''}`)
    .replace('@@BODY@@', () => body);
}
