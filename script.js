const API_URL = "http://127.0.0.1:5000";

async function generatePassword() {

    const data = {

        length: parseInt(document.getElementById("length").value),

        upper: document.getElementById("upper").checked,

        lower: document.getElementById("lower").checked,

        digits: document.getElementById("digits").checked,

        symbols: document.getElementById("symbols").checked,

        exclude: document.getElementById("exclude").value
    };

    const response = await fetch(API_URL + "/generate", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(data)
    });

    const result = await response.json();

    document.getElementById("password").value = result.password;

    document.getElementById("strength").innerText =
        "Strength: " + result.strength;

    loadHistory();
}

function copyPassword() {

    const password = document.getElementById("password");

    password.select();

    document.execCommand("copy");

    alert("Password Copied!");
}

async function loadHistory() {

    const response = await fetch(API_URL + "/history");

    const history = await response.json();

    const historyList = document.getElementById("history");

    historyList.innerHTML = "";

    history.reverse().forEach(item => {

        const li = document.createElement("li");

        li.innerText = item;

        historyList.appendChild(li);
    });
}

loadHistory();