import React from 'react'
// import Admin from './components/Admin'
import AddBook from './pages/Admin/AddInventory/AddBook'
import AddIO_Cable from './pages/Admin/AddInventory/AddIO_Cable'
import AddDevice from './pages/Admin/AddInventory/AddDevice'
import AddEquipment from './pages/Admin/AddInventory/AddEquipment'

function App() {

  return (
    <>
      <AddBook />
      <hr />
      <AddIO_Cable />
      <hr />
      <AddEquipment />
      <hr />
      <AddDevice />
    </>
  )
}

export default App
