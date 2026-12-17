document.addEventListener("DOMContentLoaded", () => {
    const campo = document.querySelector("#q");
    if(!campo) return;

    const clave = "plan_busqueda";
    try {
        if(!campo.value){
            campo.value = localStorage.getItem(clave) || "";
        }
        campo.addEventListener("input", () => {
            localStorage.setItem(clave, campo.value);
        });

        const limpiar = document.querySelector("[data-limpiar-busqueda]");
        if(limpiar){
            limpiar.addEventListener("click", () => localStorage.removeItem(clave));
        }
    }
    catch(error) {
        // Si el navegador bloquea el almacenamiento, la búsqueda normal sigue funcionando.
        console.warn("No se pudo acceder a localStorage:", error);
    }
});