import React from "react"

export default function addEquipment() {
    
    const [manufacturers, setManufacturers] = React.useState<string[]>(["", "", "", ""])
    const [equipmentTypes, setEquipmentTypes] = React.useState<string[]>(["","","",""])
    const [formData, setFormData] = React.useState(
        {
            equipmentName: "",
            description: "",
            equipmentType: "",
            manufacturer: ""

        }
    )
    const id = React.useId()
    function handleOnChange(event: React.FormEvent<HTMLInputElement>) {
        const {name, value} = event.currentTarget
        setFormData(oldFormData => {
            return {
                ...oldFormData,
                [name]: value
            }
        })
    }

    function handleSubmit(event: React.FormEvent<HTMLFormElement>){
        event.preventDefault()

        // prevent submitting if required fields are empty
        if (!formData.equipmentName || !formData.equipmentType){
            alert("Required fields are missing")
            return
        }

        // TODO submit formData to API
        console.log(formData)
    }

    return(
        
        <form className="form" onSubmit={handleSubmit}>
            <label htmlFor={id+"-equipmentName"}>Equipment Names</label>
            <br />
            <input 
            type="text"
            className="form--input required"
            name="equipmentName"
            value={formData.equipmentName}
            onChange={handleOnChange}
            id={id+"-equipmentName"}
            />
            <br />
            <label htmlFor={id+"-description"}>Description</label>
            <br />
            <textarea 
            type="text"
            className="form--input required"
            name="description"
            value={formData.description}
            onChange={handleOnChange}
            id={id+"-description"}
            />
            <br />
            <label htmlFor={id+"-equipmentType"}>Equipment Type</label>
            <br />
            <input 
            type="search"
            className="form--input required"
            name="equipmentType"
            value={formData.equipmentType}
            onChange={handleOnChange}
            id={id+"-equipmentType"}
            list={id+"-equipmentTypeDatalist"}
            />
            <datalist id={id+"-equipmentTypeDatalist"}>
                {equipmentTypes.map((equipmentType, index) => <option value={equipmentType} key={index} />)}
            </datalist>
            <br />
            <label htmlFor={id+"-manufacturer"}>Manufacturer</label>
            <br />
            <input 
                type="search"
                className="form--input required"
                name="manufacturer"
                value={formData.manufacturer}
                onChange={handleOnChange}
                id={id+"-manufacturer"}
                list={id+"manufacturerDatalist"}
            />
            <br />
            <datalist id={id+"manufacturerDatalist"}>
                {manufacturers.map((manufacturer, index) => <option value={manufacturer} key={index} />)}
            </datalist>
            <button>Submit</button>
        </form>
    )
}