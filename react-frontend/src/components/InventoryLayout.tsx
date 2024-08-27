import InventoryNavBar from "./InventoryNavBar"
import { Outlet } from "react-router-dom"



export default function InventoryLayout() {
    return (
        <>
            <InventoryNavBar />
            <br />
            <Outlet />
        </>
    )
}