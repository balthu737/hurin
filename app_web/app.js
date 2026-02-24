const API_URL = "http://127.0.0.1:5000/api";

async function cargar_datos() {
    const nombre = document.getElementById("nombre").value;
    const remito_id = document.getElementById("remitoId").value;
    const imagenInput = document.getElementById("imagen");
    if (!nombre || !remito_id || imagenInput.files.length === 0) {
        alert("Faltan datos");
        return;
    }
    const formData = new FormData();
    formData.append("nombre_cliente", nombre);
    formData.append("numero_remito", remito_id);
    formData.append("imagen", imagenInput.files[0]);
    const response = await fetch(`${API_URL}/cargar_datos`, {
        method: "POST",
        body: formData
    });
    const data = await response.json();
    alert(data.message);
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
