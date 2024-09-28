import React from "react"
import { Link } from "react-router-dom"



// insert expected props template

export default function InventoryNavBar() {

    return (
        <div className="inventory-nav-bar">
            <br />
            <div className="nav-list">
                Category
                <br />
                <Link to="/inventory/book-table">Book</Link>
                <br />
                <Link to="/inventory/device-table">Device</Link>
                <br />
                <Link to="/inventory/io-cable-table">IO Cable</Link>
                <br />
                <Link to="/inventory/equipment-table">Equipment</Link>
                <br />
                <Link to="/inventory/inventory-item-template">Inventory Item Example</Link>
                <br />
            </div>
        </div>
    )
}