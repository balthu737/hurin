const API_URL = "http://localhost:5000/api/automatico"

async function cargar_datos() {
    const imagenInput = document.getElementById("imagen");
    if (!imagenInput.isDefaultNamespace.length === 0){
        alert("Faltan datos");
        return;
    }
    const formData = new FormData();
    formData.append("imagen", imagenInput.files[0])
    const response = await fetch(`${API_URL}/cargar_datos`, {
        method: "POST",
        body: formData
    });
    const data = await response.json();
    alert(data.message);
}