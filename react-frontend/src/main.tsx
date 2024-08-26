import React from 'react'
import ReactDOM from 'react-dom/client'
import 'bootstrap/dist/css/bootstrap.css'
import { BrowserRouter, Routes, Route } from 'react-router-dom'

import Layout from './components/Layout.tsx'
import Home from './pages/Home.tsx'
import Inventory from './pages/Inventory.tsx'
import History from './pages/History.tsx'
import Logout from './pages/Logout.tsx'

import AdminLayout from './components/AdminLayout.tsx'
import AddBook from './pages/Admin/AddInventory/AddBook.tsx'
import AddDevice from './pages/Admin/AddInventory/AddDevice.tsx'
import AddEquipment from './pages/Admin/AddInventory/AddEquipment.tsx'
import AddIO_Cable from './pages/Admin/AddInventory/AddIO_Cable.tsx'
import CheckInInventory from './pages/Admin/CheckInInventory.tsx'
import EditInventory from './pages/Admin/EditInventory.tsx'
import DeleteInventory from './pages/Admin/DeleteInventory.tsx'
import RetireInventory from './pages/Admin/RetireInventory.tsx'
import ManageUsers from './pages/Admin/ManageUsers.tsx'



ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<Home />} />
          <Route path="inventory" element={<Inventory />} />
          <Route path="history" element={<History />} />
          <Route path="logout" element={<Logout />} />
          <Route path="admin" element={<AdminLayout />}>
            <Route index element={<CheckInInventory />} />
            <Route path="add-book" element={<AddBook />} />
            <Route path="add-device" element={<AddDevice />} />
            <Route path="add-equipment" element={<AddEquipment />} />
            <Route path="add-io-cable" element={<AddIO_Cable />} />
            
            <Route path="edit-inventory" element={<EditInventory />} />
            <Route path="delete-inventory" element={<DeleteInventory />} />
            <Route path="retire-inventory" element={<RetireInventory />} />
            <Route path="manage-users" element={<ManageUsers />} />
          </Route>
        </Route>
      </Routes>
    </BrowserRouter>
  </React.StrictMode>
)
