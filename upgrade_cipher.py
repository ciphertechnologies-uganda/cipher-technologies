from pathlib import Path
import re

p = Path("index.html")
s = p.read_text()
Path("index.html.pre-upgrade").write_text(s)

def replace_once(pattern, replacement, text, label):
    result, count = re.subn(pattern, replacement, text, count=1, flags=re.S)
    if count != 1:
        raise SystemExit(f"STOP: Could not safely update {label}. Original file preserved.")
    return result

# 1. Premium styling
css = r"""
/* CIPHER CORPORATE UPGRADE */
.pricing-grid,.case-grid {
  display:grid;
  grid-template-columns:repeat(3,minmax(0,1fr));
  gap:20px;
}
.case-grid { grid-template-columns:repeat(2,minmax(0,1fr)); }
.case-card,.founder-card {
  background:var(--panel);
  border:1px solid var(--border);
  border-radius:14px;
  overflow:hidden;
}
.case-preview {
  min-height:175px;
  display:grid;
  place-items:center;
  background:radial-gradient(circle,#164477,#071020 70%);
  border-bottom:1px solid var(--border);
  color:var(--cyan);
  font-size:55px;
}
.case-body {padding:23px}
.case-body p,.founder-card p {
  color:var(--muted);
  font-size:13px;
  margin:10px 0;
}
.case-body h3 {margin:8px 0}
.case-label {
  color:var(--cyan);
  font-size:10px;
  font-weight:800;
  letter-spacing:1.5px;
}
.case-status {
  display:inline-block;
  padding:5px 10px;
  border:1px solid var(--border);
  border-radius:20px;
  font-size:10px;
  margin-top:10px;
}
.founder-layout {
  display:grid;
  grid-template-columns:260px 1fr;
  gap:30px;
  align-items:center;
  max-width:850px;
  margin:auto;
}
.founder-photo-placeholder {
  min-height:270px;
  display:grid;
  place-items:center;
  background:linear-gradient(145deg,#123c69,#071020);
  border:1px dashed var(--cyan);
  border-radius:15px;
  color:var(--cyan);
  font-size:55px;
}
.founder-card {padding:28px}
.pricing-note {
  color:var(--muted);
  font-size:12px;
  margin-top:25px;
  text-align:center;
}
.ai-panel {
  max-width:760px;
  margin:auto;
  border:1px solid var(--border);
  border-radius:16px;
  background:var(--panel);
  padding:24px;
}
.ai-messages {
  height:300px;
  overflow-y:auto;
  display:flex;
  flex-direction:column;
  gap:12px;
  padding:12px 0;
}
.ai-message {
  padding:12px 15px;
  border-radius:12px;
  max-width:88%;
  font-size:13px;
  white-space:pre-wrap;
}
.ai-message.bot {background:var(--panel2);align-self:flex-start}
.ai-message.user {background:#126bc0;align-self:flex-end;color:white}
.ai-input-row {display:flex;gap:10px}
.ai-input-row input {flex:1;min-width:0}
.ai-status {font-size:11px;color:var(--muted);margin-top:10px}
@media(max-width:750px) {
  .pricing-grid,.case-grid {grid-template-columns:1fr}
  .founder-layout {grid-template-columns:1fr}
  .founder-photo-placeholder {min-height:190px}
}
"""

s = s.replace("</style>", css + "\n</style>", 1)

# 2. Navigation
s = s.replace(
    '<a href="#about">About</a>',
    '<a href="#about">About</a>\n      <a href="#founder">Founder</a>\n      <a href="#ai-assistant">AI Assistant</a>',
    1
)

# 3. Pricing
pricing = """
<section class="section" id="websites">
 <div class="container">
  <div class="section-heading">
   <span class="eyebrow">CLEAR PRICING. REAL VALUE.</span>
   <h2>Website <span class="gradient">Packages</span></h2>
   <p>Professional digital experiences with transparent starting prices.</p>
  </div>
  <div class="pricing-grid">
   <article class="package-card">
    <h3>Basic</h3>
    <p>For individuals, startups and small businesses.</p>
    <div class="price">UGX 450,000+</div>
    <span class="case-label">5–7 WORKING DAYS</span>
    <ul>
     <li>Professional landing page</li>
     <li>Mobile-responsive design</li>
     <li>WhatsApp contact integration</li>
     <li>Contact information and links</li>
     <li>Basic SEO setup</li>
    </ul>
    <a href="#order" class="btn">Choose Basic</a>
   </article>
   <article class="package-card featured">
    <span class="product-category">RECOMMENDED</span>
    <h3>Business</h3>
    <p>For growing businesses that need a stronger online presence.</p>
    <div class="price">UGX 950,000+</div>
    <span class="case-label">10–15 WORKING DAYS</span>
    <ul>
     <li>Up to 5 main pages</li>
     <li>Custom professional design</li>
     <li>Contact and inquiry forms</li>
     <li>Portfolio or services showcase</li>
     <li>SEO foundations</li>
     <li>Social media integration</li>
    </ul>
    <a href="#order" class="btn">Choose Business</a>
   </article>
   <article class="package-card">
    <h3>Premium</h3>
    <p>For organizations requiring advanced digital experiences.</p>
    <div class="price">UGX 2,000,000+</div>
    <span class="case-label">3–5 WEEKS</span>
    <ul>
     <li>Custom website architecture</li>
     <li>Advanced functionality</li>
     <li>Custom integrations</li>
     <li>Advanced pages and features</li>
     <li>Performance optimization</li>
     <li>Launch assistance</li>
    </ul>
    <a href="#order" class="btn">Choose Premium</a>
   </article>
  </div>
  <p class="pricing-note">
   Starting prices are indicative. Final quotations depend on project scope.
   Domain, hosting, paid services and third-party fees are quoted separately
   where applicable.
  </p>
 </div>
</section>
"""
s = replace_once(
    r'<section class="section" id="websites">.*?</section>',
    pricing, s, "website packages"
)

# 4. Product portfolio: no fake client results or screenshots
portfolio = """
<section class="section dark-section" id="portfolio">
 <div class="container">
  <div class="section-heading">
   <span class="eyebrow">CIPHER INNOVATION LAB</span>
   <h2>Our Products & <span class="gradient">Projects</span></h2>
   <p>Explore technology initiatives being developed within the Cipher ecosystem.</p>
  </div>
  <div class="case-grid">
   <article class="case-card">
    <div class="case-preview">◈</div>
    <div class="case-body">
     <span class="case-label">ARTIFICIAL INTELLIGENCE</span>
     <h3>Cipher A2</h3>
     <p><b>Problem space:</b> Making digital assistance and everyday interactions more accessible.</p>
     <p><b>What we're building:</b> An intelligent assistant initiative exploring voice interaction and digital productivity.</p>
     <p><b>Current outcome:</b> Development initiative. No measured public results claimed.</p>
     <span class="case-status">IN DEVELOPMENT</span>
     <p><a class="btn" href="products/cipher-a2.html">Explore Project</a></p>
    </div>
   </article>
   <article class="case-card">
    <div class="case-preview">▤</div>
    <div class="case-body">
     <span class="case-label">EDUCATION TECHNOLOGY</span>
     <h3>Cipher Study</h3>
     <p><b>Problem space:</b> Making digital learning resources easier to access and organize.</p>
     <p><b>What we're building:</b> A learning-platform initiative bringing education and technology together.</p>
     <p><b>Current outcome:</b> Product initiative. Public user outcomes are not yet published.</p>
     <span class="case-status">PRODUCT INITIATIVE</span>
     <p><a class="btn" href="products/cipher-study.html">Explore Project</a></p>
    </div>
   </article>
   <article class="case-card">
    <div class="case-preview">✧</div>
    <div class="case-body">
     <span class="case-label">ARTIFICIAL INTELLIGENCE</span>
     <h3>Echo AI</h3>
     <p><b>Problem space:</b> Exploring new ways people can interact with intelligent digital experiences.</p>
     <p><b>What we're building:</b> An experimental AI innovation.</p>
     <p><b>Current outcome:</b> Experimental initiative. No performance claims published.</p>
     <span class="case-status">EXPERIMENTAL</span>
     <p><a class="btn" href="products/echo-ai.html">Explore Project</a></p>
    </div>
   </article>
   <article class="case-card">
    <div class="case-preview">↗</div>
    <div class="case-body">
     <span class="case-label">FINANCIAL TECHNOLOGY</span>
     <h3>Trading Pro</h3>
     <p><b>Problem space:</b> Understanding digital tools for market analysis and trading workflows.</p>
     <p><b>What we're building:</b> A financial technology initiative exploring trading and market-analysis tools.</p>
     <p><b>Current outcome:</b> Product showcase. No investment-performance claims made.</p>
     <span class="case-status">PRODUCT INITIATIVE</span>
     <p><a class="btn" href="products/trading-pro.html">Explore Project</a></p>
    </div>
   </article>
  </div>
  <p class="pricing-note">
   These are Cipher's own product initiatives, not client case studies.
   Visual concept panels are not actual product screenshots. Real screenshots
   and verified project outcomes will be added when available.
  </p>
 </div>
</section>
"""
s = replace_once(
    r'<section class="section dark-section" id="portfolio">.*?</section>',
    portfolio, s, "portfolio"
)

# 5. How we work
process = """
<section class="section" id="process">
 <div class="container">
  <div class="section-heading">
   <span class="eyebrow">A CLEAR DEVELOPMENT JOURNEY</span>
   <h2>How We <span class="gradient">Work</span></h2>
   <p>From the first conversation to launch and handover.</p>
  </div>
  <div class="steps">
   <div class="step"><div class="step-number">01</div>
    <h3>Discover</h3><p>We discuss your goals, audience, requirements and budget.</p></div>
   <div class="step"><div class="step-number">02</div>
    <h3>Plan</h3><p>We agree on the scope, deliverables, quotation and timeline before development.</p></div>
   <div class="step"><div class="step-number">03</div>
    <h3>Develop</h3><p>We design and build the solution, share progress and collect your feedback.</p></div>
   <div class="step"><div class="step-number">04</div>
    <h3>Launch</h3><p>We test, obtain your approval, deploy and hand over the agreed deliverables.</p></div>
  </div>
 </div>
</section>
"""
s = replace_once(
    r'<!-- PROCESS -->.*?<!-- ABOUT -->',
    process + "\n<!-- ABOUT -->", s, "development process"
)

# 6. Founder profile (photo deliberately not fabricated)
founder = """
<section class="section" id="founder">
 <div class="container">
  <div class="section-heading">
   <span class="eyebrow">THE PERSON BEHIND CIPHER</span>
   <h2>Meet the <span class="gradient">Founder</span></h2>
  </div>
  <div class="founder-layout">
   <div class="founder-photo-placeholder" aria-label="Founder photo to be added">
    KM
   </div>
   <div class="founder-card">
    <span class="case-label">FOUNDER</span>
    <h2>Kaggwa Michael</h2>
    <p><b>Known as:</b> Cipher</p>
    <p>
     Founder of Cipher Technologies, guiding the company's vision
     and its initiatives in software, artificial intelligence,
     digital products and technology development.
    </p>
    <p>
     Cipher Technologies is being built around a commitment to
     innovation, integrity, useful technology and continuous development.
    </p>
    <p class="pricing-note">
     Official founder portrait will be added after the founder supplies
     an approved photograph.
    </p>
   </div>
  </div>
 </div>
</section>
"""
s = s.replace("<!-- TESTIMONIALS -->", founder + "\n<!-- TESTIMONIALS -->", 1)

# 7. Remove the fake testimonial card
testimonial = """
<section class="section">
 <div class="container">
  <div class="section-heading">
   <span class="eyebrow">CUSTOMER EXPERIENCE</span>
   <h2>Client <span class="gradient">Testimonials</span></h2>
   <p>We publish feedback only after receiving the client's permission.</p>
  </div>
  <div class="testimonial">
   <h3>Verified client feedback coming soon</h3>
   <p>
    No testimonials are published yet. We will add genuine client
    comments with approved names and business details as projects
    are completed.
   </p>
  </div>
 </div>
</section>
"""
s = replace_once(
    r'<section class="section">\s*<div class="container">\s*<div class="section-heading">\s*<span class="eyebrow">CUSTOMER EXPERIENCE</span>.*?</section>',
    testimonial, s, "testimonials"
)

# 8. Real AI assistant interface
assistant = """
<section class="section dark-section" id="ai-assistant">
 <div class="container">
  <div class="section-heading">
   <span class="eyebrow">MEET THE CIPHER AI ASSISTANT</span>
   <h2>Ask <span class="gradient">Cipher AI</span></h2>
   <p>Ask about our services, products, website packages or how to start a project.</p>
  </div>
  <div class="ai-panel">
   <div class="case-label">CIPHER AI / CUSTOMER SUPPORT</div>
   <div class="ai-messages" id="aiMessages" aria-live="polite">
    <div class="ai-message bot">
     Hello! I'm the Cipher Technologies AI assistant.
     Ask me about our services, products or website packages.
    </div>
   </div>
   <form id="aiForm">
    <div class="ai-input-row">
     <input id="aiInput" type="text" maxlength="1000"
       placeholder="Ask Cipher AI a question..." required>
     <button class="btn" type="submit" id="aiSend">Send</button>
    </div>
   </form>
   <p class="ai-status" id="aiStatus">
    AI connection will be activated after the secure backend is deployed.
   </p>
  </div>
 </div>
</section>
"""
s = s.replace("<!-- CONTACT -->", assistant + "\n<!-- CONTACT -->", 1)

# 9. AI browser code. API key stays on the server.
ai_js = r"""
// CIPHER AI CUSTOMER ASSISTANT
// Replace this URL after deploying the Cloudflare Worker.
const CIPHER_AI_ENDPOINT = "https://YOUR-WORKER-NAME.YOUR-SUBDOMAIN.workers.dev";

const aiForm = document.getElementById("aiForm");
const aiInput = document.getElementById("aiInput");
const aiMessages = document.getElementById("aiMessages");
const aiStatus = document.getElementById("aiStatus");
let aiHistory = [];

function addAIMessage(text, role) {
  const item = document.createElement("div");
  item.className = "ai-message " + role;
  item.textContent = text;
  aiMessages.appendChild(item);
  aiMessages.scrollTop = aiMessages.scrollHeight;
}

if (aiForm) {
  aiForm.addEventListener("submit", async function(event) {
    event.preventDefault();
    const question = aiInput.value.trim();
    if (!question) return;

    if (CIPHER_AI_ENDPOINT.includes("YOUR-WORKER-NAME")) {
      aiStatus.textContent =
        "The secure AI backend has not been connected yet.";
      return;
    }

    addAIMessage(question, "user");
    aiInput.value = "";
    aiStatus.textContent = "Cipher AI is thinking...";
    aiHistory.push({role:"user", content:question});

    const button = document.getElementById("aiSend");
    button.disabled = true;

    try {
      const response = await fetch(CIPHER_AI_ENDPOINT, {
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({messages:aiHistory.slice(-10)})
      });

      const data = await response.json();
      if (!response.ok) throw new Error(data.error || "AI request failed.");

      addAIMessage(data.reply, "bot");
      aiHistory.push({role:"assistant", content:data.reply});
      aiStatus.textContent = "Connected to Cipher AI.";
    } catch (error) {
      addAIMessage("Sorry, the AI service is temporarily unavailable. Please contact Cipher on WhatsApp.", "bot");
      aiStatus.textContent = error.message;
    } finally {
      button.disabled = false;
    }
  });
}
"""
s = s.replace("</script>", ai_js + "\n</script>", 1)

p.write_text(s)

# 10. Secure OpenAI backend for Cloudflare Workers
worker_dir = Path("cipher-ai-worker")
worker_dir.mkdir(exist_ok=True)

worker = r'''
const ALLOWED_ORIGIN = "https://ciphertechnologies-uganda.github.io";
const MODEL = "gpt-4.1-mini";

const SYSTEM_PROMPT = `
You are Cipher AI, the customer-support assistant for Cipher Technologies,
an emerging technology company based in Kampala, Uganda.

Founder: Kaggwa Michael, known as Cipher.

Services: website development, AI development, mobile apps, custom software,
UI/UX and graphic design, IT consultancy and automation.

Website starting packages:
Basic: UGX 450,000+, estimated 5-7 working days.
Business: UGX 950,000+, estimated 10-15 working days.
Premium: UGX 2,000,000+, estimated 3-5 weeks.

These are indicative starting prices. Final quotations depend on scope.
Domain, hosting, paid services and third-party fees may be separate.

Cipher products:
Cipher A2: AI assistant initiative.
Cipher Study: digital education initiative.
Echo AI: experimental AI initiative.
Trading Pro: financial technology initiative.

These are product initiatives, not claims of completed client deployments.
Do not invent customer names, testimonials, project results, statistics,
partnerships, awards, guarantees or product capabilities.
If you do not know an answer, say so and offer the official contact details.

WhatsApp: +256 752 247 115
Email: ciphertechnologies.co.ac.uq1@gmail.com

Be professional, friendly and concise. Do not provide investment guarantees
or personalized financial advice. Do not claim to execute transactions.
`;

function cors(origin) {
  const allowed = origin === ALLOWED_ORIGIN ||
    origin === "http://localhost:8000" ||
    origin === "http://127.0.0.1:8000";

  return {
    "Access-Control-Allow-Origin": allowed ? origin : ALLOWED_ORIGIN,
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Vary": "Origin"
  };
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";

    if (request.method === "OPTIONS") {
      return new Response(null, {
        status:204,
        headers:cors(origin)
      });
    }

    if (request.method !== "POST") {
      return Response.json({error:"Method not allowed."}, {
        status:405, headers:cors(origin)
      });
    }

    if (!env.OPENAI_API_KEY) {
      return Response.json({error:"AI service is not configured."}, {
        status:503, headers:cors(origin)
      });
    }

    try {
      const body = await request.json();
      if (!Array.isArray(body.messages) || body.messages.length === 0) {
        return Response.json({error:"Please send a message."}, {
          status:400, headers:cors(origin)
        });
      }

      const messages = body.messages.slice(-10)
        .filter(m =>
          ["user","assistant"].includes(m.role) &&
          typeof m.content === "string"
        )
        .map(m => ({
          role:m.role,
          content:m.content.slice(0,1000)
        }));

      if (!messages.length || messages[messages.length-1].role !== "user") {
        return Response.json({error:"Invalid conversation."}, {
          status:400, headers:cors(origin)
        });
      }

      const aiResponse = await fetch("https://api.openai.com/v1/responses", {
        method:"POST",
        headers:{
          "Authorization":"Bearer " + env.OPENAI_API_KEY,
          "Content-Type":"application/json"
        },
        body:JSON.stringify({
          model:MODEL,
          instructions:SYSTEM_PROMPT,
          input:messages,
          max_output_tokens:500
        })
      });

      const result = await aiResponse.json();

      if (!aiResponse.ok) {
        return Response.json({error:"AI provider request failed."}, {
          status:502, headers:cors(origin)
        });
      }

      const reply = result.output
        ?.flatMap(item => item.content || [])
        .filter(item => item.type === "output_text")
        .map(item => item.text)
        .join("\n");

      if (!reply) {
        return Response.json({error:"No response received."}, {
          status:502, headers:cors(origin)
        });
      }

      return Response.json({reply}, {
        headers:cors(origin)
      });

    } catch (error) {
      return Response.json({error:"Unable to process this request."}, {
        status:500, headers:cors(origin)
      });
    }
  }
};
'''

(worker_dir / "worker.js").write_text(worker)
(worker_dir / "wrangler.toml").write_text(
    'name = "cipher-ai-assistant"\n'
    'main = "worker.js"\n'
    'compatibility_date = "2026-12-08"\n'
)

# Keep local secrets out of Git
gitignore = Path(".gitignore")
existing = gitignore.read_text() if gitignore.exists() else ""
for entry in [".dev.vars", ".env", ".env.*", "node_modules/"]:
    if entry not in existing.splitlines():
        existing += "\n" + entry
gitignore.write_text(existing.strip() + "\n")

print("\nCIPHER WEBSITE UPGRADE COMPLETE")
print("Backup: index.html.pre-upgrade")
print("Created: cipher-ai-worker/worker.js")
print("Created: cipher-ai-worker/wrangler.toml")
print("Testimonials and real photographs were not fabricated.")
print("The AI interface needs its secure backend deployment.")
