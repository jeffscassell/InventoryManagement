import React from "react"
import Footer from "./Footer"



export default function AddIO_Cable() {

    const startingState = {
        cableType: "",
        length: "",
        version: "",
        description: "",
        usbConnectorA: "",
        usbConnectorB: ""
    }
    const [formData, setFormData] = React.useState(startingState)
    // let requiredFields = [formData.cableType, formData.length]
    const [requiredFields, setRequiredFields] = React.useState([formData.cableType, formData.length])
    
    const cableTypes = ["Ethernet", "Power", "USB", "Lightning", "Thunderbolt"]
    const usbConnectors = ["USB-A", "USB-B", "USB-C", "Mini", "Micro"]
    
    
    
    React.useEffect(() => {
        if (formData.cableType === "USB")
            setRequiredFields([formData.cableType, formData.length, formData.usbConnectorA, formData.usbConnectorB])
        else {
            setRequiredFields([formData.cableType, formData.length])

            // TODO check if this is necessary during API implementation
            // clear the USB end connection inputs (in case this interferes with API processing down the line)
            if (formData.usbConnectorA || formData.usbConnectorB)
                setFormData(oldFormData => ({...oldFormData, usbConnectorA: "", usbConnectorB: ""}))
        }

        // if (formData.cableType === "USB")
        //     requiredFields = [formData.cableType, formData.length, formData.usbConnectorA, formData.usbConnectorB]
        // else {
        //     requiredFields = [formData.cableType, formData.length]

        //     // TODO check if this is necessary during API implementation
        //     // clear the USB end connection inputs (in case this interferes with API processing down the line)
        //     if (formData.usbConnectorA || formData.usbConnectorB)
        //         setFormData(oldFormData => ({...oldFormData, usbConnectorA: "", usbConnectorB: ""}))
        // }
    }, [formData.cableType, formData.length, formData.usbConnectorA, formData.usbConnectorB])
    
    // React.useEffect(() => {
        //     // retrieve cable types from API
        // }, [])
    // }
        
    function handleChange(event: React.FormEvent<HTMLInputElement> | React.FormEvent<HTMLSelectElement> | React.FormEvent<HTMLTextAreaElement>) {
        const {name, value} = event.currentTarget
        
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
                <label htmlFor="cableType">Cable Type</label>
                <br />
                <select
                    id="cableType"
                    name="cableType"
                    value={formData.cableType}
                    onChange={handleChange}
                    className="form--input required"
                >
                    <option value="">-- Choose --</option>
                    {cableTypes.map((type, index) => <option value={type} key={index}>{type}</option>)}
                </select>
                <br />
                <br />

                {formData.cableType === "USB" &&
                    <>
                        <label htmlFor="usbConnectorA">USB End Connection</label>
                        <br />
                        <select
                            id="usbConnectorA"
                            name="usbConnectorA"
                            value={formData.usbConnectorA}
                            onChange={handleChange}
                            className="form--input required"
                        >
                            <option value="">-- Choose --</option>
                                {usbConnectors.map(type => <option value={type} key={type}>{type}</option>)}
                        </select>
                        <br />
                        <br />
                        
                        <label htmlFor="usbConnectorB">USB End Connection</label>
                        <br />
                        <select
                            id="usbConnectorB"
                            name="usbConnectorB"
                            value={formData.usbConnectorB}
                            onChange={handleChange}
                            className="form--input required"
                        >
                            <option value="">-- Choose --</option>
                                {usbConnectors.map(type => <option value={type} key={type}>{type}</option>)}
                        </select>
                        <br />
                        <br />
                    </>
                }

                <label htmlFor="length">Cable Length (<strong>Inches</strong>)</label>
                <br />
                <input
                    type="text"
                    id="length"
                    name="length"
                    value={formData.length}
                    onChange={handleChange}
                    className="form--input required"
                />
                <br />
                <br />

                <label htmlFor="version">Cable Version</label>
                <br />
                <input
                    type="text"
                    id="version"
                    name="version"
                    value={formData.version}
                    onChange={handleChange}
                    className="form--input"
                />
                <br />
                <br />
                
                <label htmlFor="description">Description</label>
                <br />
                <textarea
                    cols={50}
                    rows={6}
                    id="description"
                    name="description"
                    value={formData.description}
                    onChange={handleChange}
                    className="form--input"
                />
                <br />
                <br />

                {/* TODO add storage location selection */}
                
                <Footer
                    formData={formData}
                    setFormData={setFormData}
                    startingState={startingState}
                    requiredFields={requiredFields}
                />
            </form>
        </>
    )
}