import React from "react";
import { useNavigate } from "react-router-dom";
import MenuCard from "../components/MenuCard";
import "../styles/Home.css";


export default function Home() {
const navigate = useNavigate();


return (
<div className="menu-grid-pro">
<MenuCard
title="Rutinas"
description="Ver y administrar rutinas"
onClick={() => navigate("/rutinas")}
/>


<MenuCard
title="Nueva Rutina"
description="Crear una rutina desde cero"
onClick={() => navigate("/rutinas/nueva")}
/>


<MenuCard
title="Ejercicios"
description="Ver y administrar ejercicios"
onClick={() => navigate("/ejercicios")}
/>


<MenuCard
title="Nuevo Ejercicio"
description="Crear un ejercicio nuevo"
onClick={() => navigate("/ejercicios/crear")}
/>
</div>
);
}