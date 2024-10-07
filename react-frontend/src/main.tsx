import React from 'react'
import ReactDOM from 'react-dom/client'
import 'bootstrap/dist/css/bootstrap.css'
import { BrowserRouter, Routes, Route } from 'react-router-dom'



//=========
// MAIN APP
//=========
import Layout from './components/Layout.tsx'
import Home from './pages/Home.tsx'
import History from './pages/History.tsx'
import Login from './pages/Login.tsx'
import Logout from './pages/Logout.tsx'
import Signup from './pages/Signup.tsx'
import Profile from './pages/Profile.tsx'
import RecordDetail from './pages/RecordDetail.tsx'
import ItemDetail from './pages/ItemDetail.tsx'

import InventoryLayout from './components/InventoryLayout.tsx'
import InventoryItemTemplate from './pages/SearchInventory/InventoryItemTemplate.tsx'
import Inventory from './pages/SearchInventory/Inventory.tsx'
import BookTable from './pages/SearchInventory/BookTable.tsx'
import DeviceTable from './pages/SearchInventory/DeviceTable.tsx'
import IO_CableTable from './pages/SearchInventory/IO_CableTable.tsx'
import EquipmentTable from './pages/SearchInventory/EquipmentTable.tsx'

import NotFound from './pages/NotFound.tsx'

// AUTHORIZATION
import { AuthorizationProvider } from './components/AuthorizationProvider.tsx'
import AuthorizationRequired from './components/AuthorizationRequired.tsx'

//======
// ADMIN
//======
import AdminLayout from './components/Admin/AdminLayout.tsx'

// adding inventory
import AddBook from './pages/Admin/AddInventory/AddBook.tsx'
import AddDevice from './pages/Admin/AddInventory/AddDevice.tsx'
import AddEquipment from './pages/Admin/AddInventory/AddEquipment.tsx'
import AddIO_Cable from './pages/Admin/AddInventory/AddIO_Cable.tsx'

// managing inventory
import CheckInInventory from './pages/Admin/CheckInInventory.tsx'
import EditInventory from './pages/Admin/EditInventory.tsx'
import RetireInventory from './pages/Admin/RetireInventory.tsx'

// managing users
import ManageUsers from './pages/Admin/ManageUsers.tsx'
import UserRecords from './pages/Admin/UserRecords.tsx'



ReactDOM.createRoot(document.getElementById('root')!).render(
   <React.StrictMode>
      <AuthorizationProvider>
         <BrowserRouter>
            <Routes>
               <Route path="/" element={<Layout />}>
                  <Route path="login" element={<Login />} />
                  <Route path="signup" element={<Signup />} />
                  <Route path="logout" element={<Logout />} />

                  <Route element={<AuthorizationRequired />}>
                     <Route index element={<Home />} />
                     <Route path="history" element={<History />} />
                     <Route path="profile" element={<Profile />} />
                     <Route path="record/:id" element={<RecordDetail />} />
                     <Route path="item/:serial" element={<ItemDetail />} />
                     <Route path="inventory" element={<InventoryLayout />} >
                        <Route index element={<Inventory />} />
                        <Route path="book-table" element={<BookTable />}/>
                        <Route path="device-table" element={<DeviceTable />}/>
                        <Route path="io-cable-table" element={<IO_CableTable />}/>
                        <Route path="equipment-table" element={<EquipmentTable />}/>
                        <Route path="inventory-item-template" element={<InventoryItemTemplate />}/>
                     </Route>

                     <Route element={<AuthorizationRequired adminRequired={true} />}>
                        <Route path="admin" element={<AdminLayout />}>
                           <Route index element={<CheckInInventory />} />
                           <Route path="add-book" element={<AddBook />} />
                           <Route path="add-device" element={<AddDevice />} />
                           <Route path="add-equipment" element={<AddEquipment />} />
                           <Route path="add-io-cable" element={<AddIO_Cable />} />
                           <Route path="edit-inventory" element={<EditInventory />} />
                           <Route path="retire-inventory" element={<RetireInventory />} />

                           <Route path="manage-users" element={<ManageUsers />} />
                           <Route path="user-records/:id" element={<UserRecords />} />
                        </Route>
                     </Route>
                  </Route>
               </Route>
               
               <Route path="*" element={<NotFound />} />
            </Routes>
         </BrowserRouter>
      </AuthorizationProvider>
   </React.StrictMode>
)
