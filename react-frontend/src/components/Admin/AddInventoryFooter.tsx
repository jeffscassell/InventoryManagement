import React from "react"



interface props {
    formData: Object,
    setFormData: CallableFunction,
    startingState: Object,
    requiredFields: Array<String>
}

export default function AddInventoryFooter(props: props){
    
    const [inventorySerial, setInventorySerial] = React.useState("")
    const [isSubmitDisabled, setIsSubmitDisabled] = React.useState(false)


    
    function handleAddNew() {
        // clear form data
        props.setFormData(props.startingState)

        // clear inventory serial
        setInventorySerial("")

        // enable submit button
        setIsSubmitDisabled(false)
    }

    function handleSubmit(){
        console.log(props.requiredFields)
        // prevent submitting if required fields are empty
        let isMissingRequired
        props.requiredFields.forEach(field => {
            if (!field)
                isMissingRequired = true
        })

        if (isMissingRequired){
            alert("Required field(s) are missing")
            return
        }

        // TODO temp stuff for development
        console.log(props.formData)
        setInventorySerial("ICF-1000")
        setIsSubmitDisabled(true)

        // TODO real stuff for production
        // submit formData to API
        // if success
            // disable submit button
            // retrieve inventory serial number from API
            // setInventorySerial()
    }



    return (
        <>
            <input type="button" onMouseUp={handleSubmit} disabled={isSubmitDisabled} value="Add to Inventory" />
            <input type="button" onMouseUp={handleAddNew} value="Add New..." />
            <br />
            <br />

            <label htmlFor="inventorySerial">Inventory Serial Number</label>
            <br />
            <input
                id="inventorySerial"
                type="text"
                className="readOnly"
                value={inventorySerial}
                readOnly
            />
        </>
    )
}