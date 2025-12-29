import streamlit as st
import streamlit.components.v1 as components  # HTML + JS embed

st.set_page_config(
    page_title="Nano Banana Bulk Generator",
    page_icon="🍌",
    layout="centered",
)

st.title("🍌 Nano Banana Bulk Image Generator (Puter.js inside Streamlit)")
st.write(
    "Ye app Streamlit layout use karti hai, "
    "aur andar se **Puter.js** (frontend JavaScript) se Nano Banana models call karti hai.\n\n"
    "- Koi username/password nahi\n"
    "- Koi backend API key nahi\n"
    "- Bulk mode: multiple prompts × multiple images per prompt\n"
    "- Har image ke baad Puter session clear (sign out)\n"
    "- Har image ke neeche Download link"
)

html_code = '''
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <style>
    body {
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      color: #222;
    }
    .wrapper {
      max-width: 900px;
      margin: 0 auto;
    }
    textarea {
      width: 100%;
      height: 120px;
      padding: 8px;
      box-sizing: border-box;
    }
    button {
      padding: 8px 16px;
      margin-top: 10px;
      cursor: pointer;
    }
    select, input[type="number"] {
      padding: 4px 6px;
      margin-left: 4px;
    }
    .images img {
      max-width: 100%;
      display: block;
      margin: 8px 0 6px 0;
      border-radius: 6px;
    }
    .prompt-block {
      border: 1px solid #eee;
      border-radius: 8px;
      padding: 10px 12px;
      margin-bottom: 14px;
      background: #fafafa;
    }
    .prompt-block h3 {
      margin: 0 0 6px 0;
      font-size: 16px;
    }
    .status {
      margin-top: 10px;
      color: #555;
      font-size: 14px;
    }
    .download-link {
      display: inline-block;
      font-size: 13px;
      margin-bottom: 12px;
      color: #0b7285;
      text-decoration: none;
    }
    .download-link:hover {
      text-decoration: underline;
    }
  </style>
</head>
<body>
  <div class="wrapper">
    <h2>Bulk Nano Banana Generation</h2>
    <p>
      <strong>Usage:</strong><br/>
      - Har line par ek prompt likho<br/>
      - Neeche images per prompt set karo<br/>
      - Model select karo (Gemini 3 Pro ya 2.5 Flash)<br/>
      - <em>Generate</em> dabao → sab images browser me hi banengi<br/>
      - Har image ke baad session clear ho jayega (Puter sign out)
    </p>

    <label for="prompts"><strong>Prompts (har line ek):</strong></label><br/>
    <textarea id="prompts" placeholder="Example:
A futuristic city skyline at sunset
A cute robot making coffee
A medieval castle in the clouds"></textarea>

    <div style="margin-top:8px;">
      <label for="model"><strong>Model:</strong></label>
      <select id="model">
        <option value="gemini-3-pro-image-preview">
          Nano Banana Pro (Gemini 3 Pro Image)
        </option>
        <option value="gemini-2.5-flash-image-preview">
          Nano Banana (Gemini 2.5 Flash Image)
        </option>
      </select>

      <label for="count"><strong>Images per prompt:</strong></label>
      <input id="count" type="number" value="2" min="1" max="10" />
    </div>

    <button id="generate">Bulk generate 🚀</button>

    <div id="status" class="status"></div>
    <div id="images" class="images"></div>
  </div>

  <!-- Puter.js as per Nano Banana tutorial -->
  <script src="https://js.puter.com/v2/"></script>
  <script>
    const promptsEl = document.getElementById("prompts");
    const modelEl   = document.getElementById("model");
    const countEl   = document.getElementById("count");
    const btn       = document.getElementById("generate");
    const statusEl  = document.getElementById("status");
    const imagesEl  = document.getElementById("images");

    async function generateBulk() {
      const raw = promptsEl.value || "";
      const lines = raw
        .split("\\n")
        .map(l => l.trim())
        .filter(Boolean);  // empty lines hata do

      if (!lines.length) {
        statusEl.textContent = "Please enter at least one prompt (har line ek).";
        return;
      }

      const model = modelEl.value;
      let count = parseInt(countEl.value, 10);
      if (isNaN(count) || count < 1) count = 1;
      if (count > 10) count = 10; // safety

      imagesEl.innerHTML = "";
      statusEl.textContent =
        "Generating " + lines.length + " prompt(s) × " + count + " image(s) each...";

      try {
        // Sequential: har prompt ke liye, phir uske liye 'count' images
        for (const prompt of lines) {
          const block = document.createElement("div");
          block.className = "prompt-block";

          const title = document.createElement("h3");
          title.textContent = prompt;
          block.appendChild(title);

          for (let i = 0; i < count; i++) {
            const indexLabel = document.createElement("div");
            indexLabel.style.fontSize = "12px";
            indexLabel.style.color = "#777";
            indexLabel.textContent = "Variant #" + (i + 1);
            block.appendChild(indexLabel);

            // Image generate karo (Nano Banana, Gemini model)
            const img = await puter.ai.txt2img(prompt, { model: model });
            img.style.maxWidth = "100%";
            img.style.borderRadius = "6px";
            block.appendChild(img);

            // Download link Streamlit page par hi
            const dl = document.createElement("a");
            dl.href = img.src;
            dl.download = "nano_banana_" + Date.now() + ".png";
            dl.textContent = "Download image";
            dl.className = "download-link";
            dl.target = "_blank";  // optional
            block.appendChild(dl);

            // Har image ke baad Puter session clear karo
            try {
              // Official API: puter.auth.signOut() :contentReference[oaicite:1]{index=1}
              if (puter && puter.auth && typeof puter.auth.signOut === "function") {
                puter.auth.signOut();
              }
            } catch (e) {
              console.warn("Error while signing out:", e);
            }
          }

          imagesEl.appendChild(block);
        }

        statusEl.textContent = "Done ✅ (scroll down to see all images)";
      } catch (err) {
        console.error(err);
        statusEl.textContent = "Error: " + err;
      }
    }

    btn.addEventListener("click", () => {
      generateBulk();
    });
  </script>
</body>
</html>
'''

# JS yahan iframe ke andar run karega
components.html(html_code, height=800, scrolling=True)
