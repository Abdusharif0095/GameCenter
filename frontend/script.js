async function ping() {
    const res = await fetch("http://localhost:8000/ping");
    const data = await res.json();
    document.getElementById("output").textContent = JSON.stringify(data, null, 2);
}
