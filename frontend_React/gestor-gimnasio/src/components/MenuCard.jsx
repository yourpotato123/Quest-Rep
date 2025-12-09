import React from "react";
import "../styles/MenuCard.css";


export default function MenuCard({ title, description, icon: Icon, onClick }) {
return (
<div className="menu-card-pro" onClick={onClick}>
{Icon && <Icon className="menu-card-icon" />}
<h2>{title}</h2>
<p>{description}</p>
</div>
);
}