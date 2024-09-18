import React from "react"
import AddInventoryFooter from "../../../components/Admin/AddInventoryFooter"



interface Address {
    name: string,
    value: string
}
interface Feature {
    name: string,
    checked: boolean
}
interface FormData {
    deviceName: string,
    model: string,
    modelYear: string,
    version: string,
    serialNumber: string,
    notes: string,
    manufacturer: string,
    deviceType: string,
    features: Feature[],
    addresses: Address[]
}

export default function AddDevice() {
    const startingState = {
        deviceName: "",
        model: "",
        modelYear: "",
        version: "",
        serialNumber: "",
        notes: "",
        manufacturer: "",
        deviceType: "",
        features: [
            {
                name: "feature0",
                checked: false
            }, {
                name: "feature1",
                checked: false
            }, {
                name: "feature2",
                checked: false
            }
        ],
        addresses: [
            {
                name: "Ipv4",
                value: ""
            }, {
                name: "Ipv6",
                value: ""
            }, {
                name: "MAC",
                value: ""
            }
        ]
    }
    const manufacturers = ["Yi Home", "Corsair", "Lg", "Smthng"]
    const deviceTypes = ["Camera", "Printer", "LightHub", "Thermostat"]
    // const addresses = ["Ipv4","Ipv6","MAC"]
    // const addressAttributes = {} as { [key: string]: string}
    // addresses.map((address) => {
    //     addressAttributes[address] = ""
    // })
    const id = React.useId()
    const [formData, setFormData] = React.useState<FormData>(startingState)
    const requiredFields = [formData.deviceName, formData.manufacturer, formData.deviceType]



    // React.useEffect(() => {
    // fetch device types from API
    // fetch manufacturers from API
    // fetch features from API
    // }, [])

    function handleChange(event: React.FormEvent<HTMLInputElement> | React.FormEvent<HTMLTextAreaElement>, index?: number, typeName?: string) {
        const { name, value, checked } = event.currentTarget

        setFormData(oldFormData => {
            if (typeName === "features") {
                return {
                    ...oldFormData,
                    features:
                        oldFormData.features.map((feature, loc) =>
                            loc === index ? { name: name, checked: checked } : feature
                        )
                }
            } else
                if (typeName === "addresses") {
                    return {
                        ...oldFormData,
                        addresses:
                            oldFormData.addresses.map((address, loc) =>
                                loc === index ? { name: address.name, value: value } : address
                            )
                    }
                } else
                    return {
                        ...oldFormData,
                        [name]: value
                    }
        })
    }


    return (
        <form className="form">
            <label htmlFor={id + "-deviceName"}>Device Name</label>
            <br />
            <input
                type="text"
                className="form--input required"
                name="deviceName"
                value={formData.deviceName}
                onChange={handleChange}
                id={id + "-deviceName"}
            />
            <br />
            <br />

            <label htmlFor={id + "-model"}>Model</label>
            <br />
            <input
                type="text"
                className="form--input required"
                name="model"
                value={formData.model}
                onChange={handleChange}
                id={id + "-model"}
            />
            <br />
            <br />

            <label htmlFor={id + "-modelYear"}>Year</label>
            <br />
            <input
                type="text"
                className="form--input required"
                name="modelYear"
                value={formData.modelYear}
                onChange={handleChange}
                id={id + "-modelYear"}
            />
            <br />
            <br />

            <label htmlFor={id + "-version"}>Version</label>
            <br />
            <input
                type="text"
                className="form--input required"
                name="version"
                value={formData.version}
                onChange={handleChange}
                id={id + "-version"}
            />
            <br />
            <br />

            <label htmlFor={id + "-serialNumber"}>Serial Number</label>
            <br />
            <input
                type="text"
                className="form--input required"
                name="serialNumber"
                value={formData.serialNumber}
                onChange={handleChange}
                id={id + "-serialNumber"}
            />
            <br />
            <br />

            <label htmlFor={id + "-notes"}>Notes</label>
            <br />
            <textarea
                className="form--input required"
                name="notes"
                value={formData.notes}
                onChange={handleChange}
                id={id + "-notes"}

            />
            <br />
            <br />

            <label htmlFor={id + "-manufacturer"}>Manufacturer</label>
            <br />
            <input
                type="search"
                className="form--input required"
                name="manufacturer"
                value={formData.manufacturer}
                onChange={handleChange}
                id={id + "-manufacturer"}
                list={id + "manufacturerDatalist"}
            />
            <datalist id={id + "manufacturerDatalist"}>
                {manufacturers.map((manufacturer, index) => <option value={manufacturer} key={index} />)}
            </datalist>
            <br />
            <br />

            <label htmlFor={id + "-deviceType"}>Type</label>
            <br />
            <input
                type="search"
                className="form--input required"
                name="deviceType"
                value={formData.deviceType}
                onChange={handleChange}
                id={id + "-deviceType"}
                list={id + "deviceTypeDatalist"}
            />
            <datalist id={id + "deviceTypeDatalist"}>
                {deviceTypes.map((deviceType, index) => <option value={deviceType} key={index} />)}
            </datalist>
            <br />
            <br />

            <h5>Active Features</h5>
            <div className="check-list required">
                {formData.features.map((feature, index) => {
                    return (
                        <>
                            <input
                                type="checkbox"
                                className="check-list-item required"
                                name={feature.name}
                                checked={feature.checked}
                                key={index + feature.name}
                                onChange={(featuresChangeEvent) => handleChange(featuresChangeEvent, index, "features")}
                                id={id + feature.name}
                            />
                            <label key={index + feature.name + "Label"} htmlFor={id + feature.name}>{feature.name}</label>
                            <br />
                        </>)
                })
                }
            </div>
            <br />

            <h5>Addresses</h5>
            <br />
            <div className="address-list required">
                {formData.addresses.map((address, index) =>
                    <>
                        <label key={index + address.name + "Label"} htmlFor={id + address.name}>{address.name} : </label>
                        <input
                            type="text"
                            className="address-list-item required"
                            name="addresses"
                            value={address.value}
                            onChange={(addressChangeEvent) => handleChange(addressChangeEvent, index, "addresses")}
                            id={id + address.name}
                            key={index + address.name}
                        />
                        <br />
                    </>)}
            </div>

            {/* TODO add storage location selection */}
            {/* TODO add quantity selection, and modify returned serial field to include additional serials */}

            <AddInventoryFooter
                formData={formData}
                setFormData={setFormData}
                startingState={startingState}
                requiredFields={requiredFields}
            />
        </form>
    )
}