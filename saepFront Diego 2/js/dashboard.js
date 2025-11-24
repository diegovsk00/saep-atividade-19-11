document.addEventListener("DOMContentLoaded", async () => {
    const logout = document.getElementById("logout");
    const user = JSON.parse(localStorage.getItem("user"));
    console.log("user");

    logout.addEventListener("click", () => {
        alert("Saindo..");
        localStorage.removeItem("user");
        window.location.href = "index.html";
    });

    const p1 = document.createElement("p");
    p1.textContent = `Nome: ${user.nome}`;
    document.body.appendChild(p1);

    try {
        const res = await fetch("http://localhost:5000/pecas", {method: "GET" });
        const data = await res.json();
        console.log(data);

        if (res.ok) {
            localStorage.setItem("peca", JSON.stringify(data.peca));

            const lista = document.createElement("ul");
            data.peca.forEach(peca => {
                const li = document.createElement("li");
                li.textContent = 
                ` nome - ${peca.nome} - descrição da peça: ${peca.descricao} - estoque mínimo: ${peca.estoque_minimo} - id do fornecedor: ${peca.nome}`;
                lista.appendChild(li);
            });

            document.body.appendChild(lista);
        } else {
            console.error("Erro ao carregar peças:", data.error);
        }
    } catch (err) {
        console.error("Erro interno", err);
    }
});