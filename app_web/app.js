const API_URL = "http://127.0.0.1:5000/api";

async function crearRemito() {
    const numero = document.getElementById("numero").value;
    const descripcion = document.getElementById("descripcion").value;

    if (!numero) {
        alert("El número es obligatorio");
        return;
    }

    const response = await fetch(`${API_URL}/remitos`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            numero: numero,
            descripcion: descripcion
        })
    });

    const data = await response.json();
    alert(data.message);

    cargarRemitos();
}

async function cargarRemitos() {
    const response = await fetch(`${API_URL}/remitos`);
    const remitos = await response.json();

    const lista = document.getElementById("listaRemitos");
    lista.innerHTML = "";

    remitos.forEach(remito => {
        const li = document.createElement("li");
        li.textContent = `ID: ${remito.id} - Nº: ${remito.numero} - ${remito.descripcion}`;
        lista.appendChild(li);
    });
}
async function subirImagen() {
    const id = document.getElementById("remitoId").value;
    const fileInput = document.getElementById("imagen");

    if (!id || fileInput.files.length === 0) {
        alert("Falta ID o imagen");
        return;
    }

    const formData = new FormData();
    formData.append("imagen", fileInput.files[0]);

    const response = await fetch(`http://127.0.0.1:5000/api/remitos/${id}/imagen`, {
        method: "POST",
        body: formData
    });

    const data = await response.json();
    alert(data.message);
}