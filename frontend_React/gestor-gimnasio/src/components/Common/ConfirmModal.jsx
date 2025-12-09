import React from "react";

/**
 * Componente modal de confirmación reutilizable.
 * 
 * @param {boolean} isOpen - Controla si el modal está visible
 * @param {string} title - Título del modal (ej: "Confirmar eliminación")
 * @param {string} message - Mensaje descriptivo (ej: "¿Estás seguro...?")
 * @param {function} onConfirm - Función a ejecutar al confirmar (Aceptar)
 * @param {function} onCancel - Función a ejecutar al cancelar (Cerrar)
 * @param {string} confirmText - Texto del botón de confirmar (default: "Eliminar")
 * @param {string} cancelText - Texto del botón de cancelar (default: "Cancelar")
 * @param {boolean} isDestructive - Si es true, el botón de confirmar será rojo (default: true)
 */
export default function ConfirmModal({
    isOpen,
    title,
    message,
    onConfirm,
    onCancel,
    confirmText = "Eliminar",
    cancelText = "Cancelar",
    isDestructive = true
}) {
    if (!isOpen) return null;

    return (
        <div style={{
            position: "fixed",
            top: 0,
            left: 0,
            right: 0,
            bottom: 0,
            backgroundColor: "rgba(0, 0, 0, 0.5)",
            display: "flex",
            justifyContent: "center",
            alignItems: "center",
            zIndex: 1000
        }}>
            <div style={{
                backgroundColor: "white",
                borderRadius: "8px",
                padding: "24px",
                maxWidth: "400px",
                width: "90%",
                boxShadow: "0 4px 6px rgba(0, 0, 0, 0.1)"
            }}>
                <h3 style={{ marginTop: 0, marginBottom: "12px", fontSize: "1.25rem" }}>
                    {title}
                </h3>
                <p style={{ color: "#666", marginBottom: "24px", lineHeight: "1.5" }}>
                    {message}
                </p>

                <div style={{ display: "flex", justifyContent: "flex-end", gap: "12px" }}>
                    <button
                        onClick={onCancel}
                        style={{
                            padding: "8px 16px",
                            border: "1px solid #ddd",
                            borderRadius: "6px",
                            background: "white",
                            color: "#333",
                            cursor: "pointer",
                            fontSize: "14px"
                        }}
                    >
                        {cancelText}
                    </button>
                    <button
                        onClick={onConfirm}
                        style={{
                            padding: "8px 16px",
                            border: "none",
                            borderRadius: "6px",
                            background: isDestructive ? "#dc2626" : "#2563eb", // Rojo o Azul
                            color: "white",
                            cursor: "pointer",
                            fontSize: "14px",
                            fontWeight: "500"
                        }}
                    >
                        {confirmText}
                    </button>
                </div>
            </div>
        </div>
    );
}
