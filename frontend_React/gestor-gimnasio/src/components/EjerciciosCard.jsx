export default function EjerciciosCard({ onClick }) {
return (
<div className="menu-card" onClick={onClick}>
<h2>Ejercicios</h2>
<p>Ver y administrar ejercicios</p>
</div>
);
}