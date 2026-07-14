const chat = document.getElementById("chat");
const messageInput = document.getElementById("message");
const sendButton = document.getElementById("send");
const newChatButton = document.getElementById("newChat");
const charCounter = document.getElementById("charCounter");
const themeToggle = document.getElementById("themeToggle");
let chatHistory = [];
const saved = localStorage.getItem("chatHistory");
if (saved) chatHistory = JSON.parse(saved);

let isSending = false;

if (chatHistory.length === 0) {
    addMessage("bot", "👋 Hello! I'm Vertex!\n\nI'm here to help you with answers.\n\n💬 Just type your question and I'll do my best to help!");
}

messageInput.addEventListener("input", function() {
    const remaining = 2000 - this.value.length;
    charCounter.textContent = `${remaining} characters remaining`;
    charCounter.style.color = remaining < 100 ? "#ef4444" : remaining < 300 ? "#eab308" : "#64748b";
});

function addMessage(sender, text) {
    const message = document.createElement("div");
    message.className = `message ${sender}`;

    const avatar = document.createElement("div");
    avatar.className = "avatar";
    avatar.textContent = sender === "user" ? "👤" : "🤖";

    const content = document.createElement("div");
    content.className = "content";

    const name = document.createElement("div");
    name.className = "name";
    name.textContent = sender === "user" ? "You" : "Vertex AI";

    const bubble = document.createElement("div");
    bubble.className = "bubble";
    bubble.innerHTML = marked.parse(text);

    const timestamp = document.createElement("div");
    timestamp.className = "timestamp";
    timestamp.textContent = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

    content.appendChild(name);
    content.appendChild(bubble);
    content.appendChild(timestamp);

    if (sender === "bot") {
        const actions = document.createElement("div");
        actions.className = "actions";
        actions.innerHTML = `<button>👍</button><button>👎</button>`;
        content.appendChild(actions);

        const copyBtn = document.createElement("button");
        copyBtn.className = "copy-btn";
        copyBtn.innerHTML = "📋 Copy";
        copyBtn.onclick = () => {
            navigator.clipboard.writeText(bubble.innerText);
            copyBtn.innerHTML = "✅ Copied";
            setTimeout(() => copyBtn.innerHTML = "📋 Copy", 1500);
        };
        content.appendChild(copyBtn);
    }

    message.appendChild(avatar);
    message.appendChild(content);
    chat.appendChild(message);
    chat.scrollTop = chat.scrollHeight;
}

function showTypingIndicator() {
    const typing = document.createElement("div");
    typing.className = "message bot";
    typing.id = "typing-indicator";
    typing.innerHTML = `
        <div class="avatar">🤖</div>
        <div class="content">
            <div class="name">Vertex</div>
            <div class="bubble typing">
                <span></span><span></span><span></span>
            </div>
        </div>
    `;
    chat.appendChild(typing);
    chat.scrollTop = chat.scrollHeight;
}

function removeTypingIndicator() {
    const typing = document.getElementById("typing-indicator");
    if (typing) typing.remove();
}

async function sendMessage() {
    if (isSending) return;
    const message = messageInput.value.trim();
    if (!message) return;

    isSending = true;
    sendButton.disabled = true;

    addMessage("user", message);
    showTypingIndicator();
    messageInput.value = "";
    charCounter.textContent = "2000 characters remaining";

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: message })
        });
        const data = await response.json();
        removeTypingIndicator();

        if (data.error) {
            addMessage("bot", "❌ " + data.error);
        } else {
            addMessage("bot", data.reply);
        }
    } catch (error) {
        removeTypingIndicator();
        addMessage("bot", "❌ Unable to connect. Please make sure the server is running.");
    } finally {
        isSending = false;
        sendButton.disabled = false;
    }
}

function newChat() {
    chat.innerHTML = "";
    chatHistory = [];
    addMessage("bot", "👋 Hello! I'm Vertex!\n\nI'm here to help you with answers.\n\n💬 Just type your question and I'll do my best to help!");
}

messageInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
});

themeToggle.onclick = () => {
    document.body.classList.toggle("light");
    localStorage.setItem("theme", document.body.classList.contains("light"));
};

if (localStorage.getItem("theme") === "true") {
    document.body.classList.add("light");
}

sendButton.addEventListener("click", sendMessage);
newChatButton.addEventListener("click", newChat);