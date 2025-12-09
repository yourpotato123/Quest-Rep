
import jsPDF from "jspdf";
import autoTable from "jspdf-autotable";

export const generateRoutinePDF = (rutina, ejercicios) => {
    const doc = new jsPDF();

    // Attach autoTable to doc instance if not automatically attached (Removed incorrect assignment)


    // ==============================
    // 1. ENCABEZADO
    // ==============================
    doc.setFontSize(22);
    doc.setTextColor(40, 40, 40);
    doc.text(rutina.nombre, 14, 20);

    doc.setFontSize(12);
    doc.setTextColor(100, 100, 100);
    if (rutina.nivel) {
        doc.text(`Nivel: ${rutina.nivel.toUpperCase()}`, 14, 28);
    }

    if (rutina.descripcion) {
        // Split text to fit width
        const splitDesc = doc.splitTextToSize(rutina.descripcion, 180);
        doc.text(splitDesc, 14, 36);
    }

    // Línea separadora
    const startY = rutina.descripcion ? 45 : 35;
    doc.setDrawColor(200, 200, 200);
    doc.line(14, startY, 196, startY);

    // ==============================
    // 2. CALENDARIO SEMANAL
    // ==============================
    const days = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"];

    // Preparar datos para tabla
    const calendarData = [];

    // Encontrar ejercicios por día
    days.forEach(day => {
        const dayExercises = ejercicios.filter(e => e.dia_semana === day && e.rutina_id === rutina.id);
        if (dayExercises.length > 0) {
            // Formato: "Nombre (3x10 @ 50kg)"
            const formattedExercises = dayExercises.map(ex => {
                let details = "";
                if (ex.series || ex.repeticiones) details += `${ex.series || '?'}x${ex.repeticiones || '?'}`;
                if (ex.peso) details += ` @ ${ex.peso}kg`;

                return details ? `${ex.nombre} (${details})` : ex.nombre;
            }).join("\n"); // Salto de línea por ejercicio

            calendarData.push([day, formattedExercises]);
        }
    });

    // 4.1 Check for calendar data
    if (calendarData.length > 0) {
        autoTable(doc, {
            startY: startY + 10,
            head: [['Día', 'Plan de Entrenamiento']],
            body: calendarData,
            theme: 'grid',
            headStyles: { fillColor: [76, 175, 80] },
            columnStyles: {
                0: { fontStyle: 'bold', cellWidth: 30 },
                1: { cellWidth: 'auto' }
            },
            styles: { fontSize: 10, cellPadding: 3 }
        });
    } else {
        doc.text("No hay ejercicios programados.", 14, startY + 10);
    }

    // ==============================
    // 3. GUÍA DE EJERCICIOS
    // ==============================
    // Check for lastAutoTable property or calculating manually
    let finalY = (doc.lastAutoTable && doc.lastAutoTable.finalY) || (startY + 100);

    doc.setFontSize(16);
    doc.setTextColor(40, 40, 40);
    doc.text("Guía de Ejercicios", 14, finalY + 15);

    // Obtener lista única de ejercicios usados
    const uniqueExercises = [...new Map(
        ejercicios
            .filter(e => e.rutina_id === rutina.id)
            .map(item => [item.nombre, item])
    ).values()];

    const guideData = uniqueExercises.map(ex => {
        return [
            ex.nombre,
            ex.descripcion || "Sin descripción disponible.",
            ex.nota ? `Nota: ${ex.nota}` : ""
        ];
    });

    autoTable(doc, {
        startY: finalY + 25,
        head: [['Ejercicio', 'Descripción', 'Notas']],
        body: guideData,
        theme: 'striped',
        headStyles: { fillColor: [33, 150, 243] },
        columnStyles: {
            0: { fontStyle: 'bold', cellWidth: 40 },
            1: { cellWidth: 80 },
            2: { cellWidth: 'auto' }
        },
        styles: { fontSize: 9 }
    });

    // ==============================
    // 4. FOOTER
    // ==============================
    const totalPages = doc.internal.getNumberOfPages();
    for (let i = 1; i <= totalPages; i++) {
        doc.setPage(i);
        doc.setFontSize(8);
        doc.setTextColor(150, 150, 150);
        doc.text(`Generado por Gestor Gimnasio - Página ${i} de ${totalPages}`, 105, 290, { align: "center" });
    }

    // Guardar PDF
    doc.save(`Rutina_${rutina.nombre.replace(/\s+/g, '_')}.pdf`);
}