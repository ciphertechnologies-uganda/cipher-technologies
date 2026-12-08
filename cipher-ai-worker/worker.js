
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
