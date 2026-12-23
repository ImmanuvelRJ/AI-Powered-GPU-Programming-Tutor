import { marked } from "https://cdn.jsdelivr.net/npm/marked@latest/lib/marked.esm.js";
const input = document.getElementById('chat-input');
const sendBtn = document.getElementById('send-btn');
const clearBtn = document.getElementById('clear-btn');
const container = document.getElementById('chat-container');
const prompts = document.querySelectorAll('.preset');
const id=document.querySelector('#user-id').textContent;

const addMessage = (text, type) => {
  const msg = document.createElement('div');
  msg.className = `message ${type}`;
  
  if (type === 'bot') {
    console.log('Bot message:', text);
    msg.innerHTML = marked.parse(text);
  } else {
    msg.textContent = text;
  }

  container.appendChild(msg);
  container.scrollTop = container.scrollHeight;
};


const addTypingIndicator = () => {
  const typing = document.createElement('div');
  typing.className = 'message typing';
  typing.id = 'typing-indicator';
  typing.innerHTML = `<span></span><span></span><span></span>`;
  container.appendChild(typing);
  container.scrollTop = container.scrollHeight;
};

const removeTypingIndicator = () => {
  const typing = document.getElementById('typing-indicator');
  if (typing) typing.remove();
};

const sendMessage = async (output="") => {
  const text = output || input.value.trim();

  if (!text) return;

  // Show layout transition once
  if (!document.body.classList.contains('chat-active')) {
    document.body.classList.add('chat-active');
    document.querySelector('h1').classList.add('fade-out');
    document.querySelector('h2.subheading').classList.add('fade-out');
    document.querySelector('.chat-actions').style.opacity = '0';
    document.querySelector('.chat-actions').style.pointerEvents = 'none';
    container.classList.add('show');
  }


  addMessage(text, 'user');
  input.value = '';
  addTypingIndicator();
  try {
    const res = await fetch('/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ userText: text, userID: id })
    });

    const data = await res.json();
    removeTypingIndicator();
    addMessage(data.message, 'bot');
    if (data.flag!=0){
     openEditor(data.flag.trim()) 
    }

  } catch (err) {
    removeTypingIndicator();
    addMessage('Error contacting the server. Please try again later.', 'bot');
    console.error('Chat error:', err);
  }
};

sendBtn.onclick = sendMessage;

input.addEventListener('keydown', e => {
  if (e.key === 'Enter') sendMessage();
});

clearBtn.onclick = () => {
  document.body.classList.add('resetting');

  setTimeout(() => {
    // Reset content
    container.innerHTML = '';
    container.classList.remove('show');
    document.body.classList.remove('chat-active', 'resetting');

    // Reset styles and layout
    document.querySelector('h1').classList.remove('fade-out');
    document.querySelector('h2.subheading').classList.remove('fade-out');
    document.querySelector('h1').style.display = 'block';
    document.querySelector('h2.subheading').style.display = 'block';
    document.querySelector('.chat-actions').style.display = 'flex';
    document.querySelector('.chat-actions').style.opacity = '1';
    document.querySelector('.chat-actions').style.pointerEvents = 'auto';
  }, 400); // Matches animation duration
};

// Preset buttons
prompts.forEach(btn => {
  btn.onclick = () => {
    input.value = btn.textContent;
    input.focus();
  };
});

// Monaco Editor modal logic
let monacoLoaded = false;

window.openEditor = function (code="") {
  document.getElementById('editorModal').style.display = 'flex';
  window.editor.setValue(code);
};


window.closeEditor = function () {
  document.getElementById('editorModal').style.display = 'none';
};

window.runCode = async function () {
  const code = window.editor.getValue();
  const response = await fetch('/run', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ code })
  });
  const output = await response.text();
  closeEditor();
  const message = `${code}\n\nOutput:-${output}`;
  sendMessage(message);
};

require.config({ paths: { vs: 'https://cdnjs.cloudflare.com/ajax/libs/monaco-editor/0.45.0/min/vs' } });
require(['vs/editor/editor.main'], function () {
  window.editor = monaco.editor.create(document.getElementById('editor'), {
    value: '# Write your Python code here\nprint("Hello, DataTutor!")',
    language: 'python',
    theme: 'vs-dark',
    automaticLayout: true
  });
});

// Dark mode toggle button
const toggle = document.createElement('button');
toggle.setAttribute('aria-label', 'Toggle theme');
toggle.innerHTML = document.body.classList.contains('dark') ? '☀️' : '🌙';
Object.assign(toggle.style, {
  position: 'fixed',
  top: '1rem',
  right: '1rem',
  padding: '0.5rem 0.75rem',
  borderRadius: '12px',
  border: 'none',
  background: '#eef0fc',
  color: '#4a4a88',
  boxShadow: '0 2px 5px rgba(0,0,0,0.1)',
  cursor: 'pointer',
  fontWeight: '600',
  transition: 'background 0.3s',
  zIndex: '999'
});

toggle.onclick = () => {
  document.body.classList.toggle('dark');
  toggle.innerHTML = document.body.classList.contains('dark') ? '☀️' : '🌙';
};
document.body.appendChild(toggle);
