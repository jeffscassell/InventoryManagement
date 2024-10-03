import React from "react"
import AddInventoryFooter from "../../../components/Admin/AddInventoryFooter"



export default function AddEquipment() {

    const manufacturers = ["Yi Home", "Corsair", "Lg", "Smthng"]
    const equipmentTypes = ["Card Reader", "Wifi Capture", "Laptop", "Desktop"]
    const startingState = {
        equipmentName: "",
        description: "",
        equipmentType: "",
        manufacturer: ""
    }
    const [formData, setFormData] = React.useState(startingState)
    const requiredFields = [formData.equipmentName, formData.equipmentType]
    const id = React.useId()



    function handleOnChange(event: React.FormEvent<HTMLInputElement> | React.FormEvent<HTMLTextAreaElement>) {
        const { name, value } = event.currentTarget
        setFormData(oldFormData => {
            return {
                ...oldFormData,
                [name]: value
            }
        })
    }



    return (
        <>
            <form className="form">
                <label htmlFor={id + "-equipmentName"}>Equipment Name</label>
                <br />
                <input
                    type="text"
                    className="form--input required"
                    name="equipmentName"
                    value={formData.equipmentName}
                    onChange={handleOnChange}
                    id={id + "-equipmentName"}
                />
                <br />
                <br />

                <label htmlFor={id + "-description"}>Description</label>
                <br />
                <textarea
                    className="form--input required"
                    name="description"
                    value={formData.description}
                    onChange={handleOnChange}
                    id={id + "-description"}
                />
                <br />
                <br />

                <label htmlFor={id + "-equipmentType"}>Equipment Type</label>
                <br />
                <input
                    type="search"
                    className="form--input required"
                    name="equipmentType"
                    value={formData.equipmentType}
                    onChange={handleOnChange}
                    id={id + "-equipmentType"}
                    list={id + "-equipmentTypeDatalist"}
                />
                <datalist id={id + "-equipmentTypeDatalist"}>
                    {equipmentTypes.map((equipmentType, index) => <option value={equipmentType} key={index} />)}
                </datalist>
                <br />
                <br />

                <label htmlFor={id + "-manufacturer"}>Manufacturer</label>
                <br />
                <input
                    type="search"
                    className="form--input required"
                    name="manufacturer"
                    value={formData.manufacturer}
                    onChange={handleOnChange}
                    id={id + "-manufacturer"}
                    list={id + "manufacturerDatalist"}
                />
                <datalist id={id + "manufacturerDatalist"}>
                    {manufacturers.map((manufacturer, index) => <option value={manufacturer} key={index} />)}
                </datalist>
                <br />
                <br />

                {/* TODO add storage location selection */}
                {/* TODO add quantity selection, and modify returned serial field to include additional serials */}

                <AddInventoryFooter
                    formData={formData}
                    setFormData={setFormData}
                    startingState={startingState}
                    requiredFields={requiredFields}
                />
            </form>
        </>
    )
}