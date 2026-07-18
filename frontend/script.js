const API_BASE = "http://127.0.0.1:8000";

const convertSound = new Audio("money.mp3");

const currencySymbols = {
    USD: "$",
    NPR: "Rs.",
    EUR: "€",
    GBP: "£",
    INR: "₹",
    AUD: "A$",
    JPY: "¥",
    CNY: "¥"
};

function formatCurrency(code, amount) {
    const symbol = currencySymbols[code] || code + " ";
    return `${symbol}${amount}`;
}

function animateNumber(el, from, to, prefix, suffix, duration = 600) {
    const start = performance.now();
    function tick(now) {
        const progress = Math.min((now - start) / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        const current = from + (to - from) * eased;
        el.textContent = `${prefix}${current.toFixed(2)}${suffix}`;
        if (progress < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
}

document.getElementById("convert-btn").addEventListener("click", async () => {
    const amount = document.getElementById("amount").value;
    const from = document.getElementById("from-currency").value;
    const to = document.getElementById("to-currency").value;

    if (!amount) {
        alert("Please enter an amount");
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/convert`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                amount: Number(amount),
                from_currency: from,
                to_currency: to
            })
        });

        if (!response.ok) {
            const errData = await response.json();
            throw new Error(errData.detail || "Conversion failed");
        }

        const data = await response.json();

        const resultEl = document.getElementById("result");

        const fromPart = formatCurrency(data.from_currency, data.amount);
        const toSymbol = currencySymbols[data.to_currency] || data.to_currency + " ";

        resultEl.innerHTML = `
            ${fromPart} = <span id="converted-number">${toSymbol}0.00</span>
            <br><small style="font-size:0.7rem; opacity:0.6;">Rate: 1 ${data.from_currency} = ${data.exchange_rate.toFixed(4)} ${data.to_currency}</small>
        `;

        const convertedEl = document.getElementById("converted-number");
        animateNumber(convertedEl, 0, data.converted_amount, toSymbol, "");

        convertSound.currentTime = 0;
        convertSound.play().catch(() => {});

        loadHistory();

    } catch (err) {
        alert(err.message || err);
        console.error(err);
    }
});

async function loadHistory() {
    try {
        const res = await fetch(`${API_BASE}/history`);
        const data = await res.json();

        const list = document.getElementById("history-list");
        list.innerHTML = "";

        data.slice().reverse().forEach(item => {
            const li = document.createElement("li");
            li.innerHTML = `
                <span>${formatCurrency(item.from_currency, item.amount)} → ${formatCurrency(item.to_currency, item.converted_amount)}</span>
                <button class="delete-btn" data-id="${item.id}">✕</button>
            `;
            list.appendChild(li);
        });

        document.querySelectorAll(".delete-btn").forEach(btn => {
            btn.addEventListener("click", async () => {
                await fetch(`${API_BASE}/history/${btn.dataset.id}`, { method: "DELETE" });
                loadHistory();
            });
        });
    } catch (err) {
        console.error("Failed to load history:", err);
    }
}

loadHistory();