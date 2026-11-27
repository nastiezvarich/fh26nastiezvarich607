var socketio = io({ transports: ["polling"] })

const messages = document.getElementById("messages")
const input = document.getElementById("message")
const sendBtn = document.getElementById("send-btn")

const createMessage = (name, msg, target = messages) => {
    const row = document.createElement("div");
    row.className = "text";
    const body = document.createElement("span");
    body.className = "message_text";
    const author = document.createElement("strong");
    author.textContent = name + ": ";
    body.append(author, document.createTextNode(msg));
    row.append(body);
    if (target === messages) {
        const stamp = document.createElement("span");
        stamp.className = "muted";
        stamp.textContent = new Date().toLocaleTimeString();
        row.append(stamp);
    }
    target.append(row);
}

socketio.on("message", (data) => {
    createMessage(data.name, data.message)
})

const sendMessage = () => {
    const message = document.getElementById("message")
    if (message.value == "") return;
    socketio.emit("message", { data: message.value })
    message.value = "";
}

input.addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        event.preventDefault();
        sendBtn.click();
    }
})

sendBtn.addEventListener("click", sendMessage)
const searchQuery = document.getElementById("search-query");
const searchResults = document.getElementById("search-results");
let searchVersion = 0;
async function searchMessages() {
    const version = ++searchVersion;
    const query = searchQuery.value.trim();
    if (!query) {
        searchResults.hidden = true;
        return;
    }
    searchResults.hidden = false;
    searchResults.textContent = "Searching…";
    try {
        const response = await fetch("/search?q=" + encodeURIComponent(query));
        if (!response.ok) throw new Error("Search failed");
        const found = await response.json();
        if (version !== searchVersion) return;
        searchResults.textContent = "Results: " + found.length;
        found.forEach(msg => createMessage(msg.name, msg.message, searchResults));
    } catch (error) {
        if (version === searchVersion) searchResults.textContent = "Search unavailable";
    }
}
document.getElementById("search-btn").addEventListener("click", searchMessages);
searchQuery.addEventListener("keydown", event => {
    if (event.key === "Enter") searchMessages();
});
