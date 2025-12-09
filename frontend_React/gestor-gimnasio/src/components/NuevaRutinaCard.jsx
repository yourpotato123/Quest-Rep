export default function NuevaRutinaCard({ onClick }) {
return (
<div className="menu-card" onClick={onClick}>
<h2>Nueva Rutina</h2>
<p>Crear una rutina desde cero</p>
</div>
);
}