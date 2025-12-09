export default function NuevoEjercicioCard({ onClick }) {
return (
<div className="menu-card" onClick={onClick}>
<h2>Nuevo Ejercicio</h2>
<p>Crear un ejercicio nuevo</p>
</div>
);
}