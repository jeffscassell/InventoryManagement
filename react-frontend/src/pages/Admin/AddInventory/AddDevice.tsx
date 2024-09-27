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
                name: "IPv4",
                value: ""
            }, {
                name: "IPv6",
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
    const [formData, setFormData] = React.useState<FormData>(startingState)
    const requiredFields = [formData.deviceName, formData.manufacturer, formData.deviceType]



    // React.useEffect(() => {
    // fetch device types from API
    // fetch manufacturers from API
    // fetch features from API
    // }, [])

    function handleChange(
        event: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>,
        index?: number,
        typeName?: string
    ) {
        if (event.target instanceof HTMLInputElement) {
            const { name, value, checked } = event.target

            setFormData(oldFormData => {
                if (typeName === "features") {
                    return {
                        ...oldFormData,
                        features:
                            oldFormData.features.map((feature, loc) =>
                                loc === index ? { name: name, checked: checked } : feature
                            )
                    }
                } else if (typeName === "addresses") {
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
        } else {
            const { name, value } = event.target

            setFormData(oldFormData => {
                return {
                    ...oldFormData,
                    [name]: value
                }
            })
        }
    }


    return (
        <form className="form">
            <label htmlFor={"deviceName"}>Device Name</label>
            <br />
            <input
                type="text"
                className="form--input required"
                name="deviceName"
                value={formData.deviceName}
                onChange={handleChange}
                id={"deviceName"}
            />
            <br />
            <br />

            <label htmlFor={"model"}>Model</label>
            <br />
            <input
                type="text"
                className="form--input required"
                name="model"
                value={formData.model}
                onChange={handleChange}
                id={"model"}
            />
            <br />
            <br />

            <label htmlFor={"modelYear"}>Year</label>
            <br />
            <input
                type="text"
                className="form--input required"
                name="modelYear"
                value={formData.modelYear}
                onChange={handleChange}
                id={"modelYear"}
            />
            <br />
            <br />

            <label htmlFor={"version"}>Version</label>
            <br />
            <input
                type="text"
                className="form--input required"
                name="version"
                value={formData.version}
                onChange={handleChange}
                id={"version"}
            />
            <br />
            <br />

            <label htmlFor={"serialNumber"}>Serial Number</label>
            <br />
            <input
                type="text"
                className="form--input required"
                name="serialNumber"
                value={formData.serialNumber}
                onChange={handleChange}
                id={"serialNumber"}
            />
            <br />
            <br />

            <label htmlFor={"notes"}>Notes</label>
            <br />
            <textarea
                className="form--input required"
                name="notes"
                value={formData.notes}
                onChange={handleChange}
                id={"notes"}
            />
            <br />
            <br />

            <label htmlFor={"manufacturer"}>Manufacturer</label>
            <br />
            <input
                type="search"
                className="form--input required"
                name="manufacturer"
                value={formData.manufacturer}
                onChange={handleChange}
                id={"manufacturer"}
                list={"manufacturerDatalist"}
            />
            <datalist id={"manufacturerDatalist"}>
                {manufacturers.map((manufacturer) => <option value={manufacturer} key={manufacturer} />)}
            </datalist>
            <br />
            <br />

            <label htmlFor={"deviceType"}>Type</label>
            <br />
            <input
                type="search"
                className="form--input required"
                name="deviceType"
                value={formData.deviceType}
                onChange={handleChange}
                id={"deviceType"}
                list={"deviceTypeDatalist"}
            />
            <datalist id={"deviceTypeDatalist"}>
                {deviceTypes.map((deviceType) => <option value={deviceType} key={deviceType} />)}
            </datalist>
            <br />
            <br />

            <h5>Active Features</h5>
            <div className="check-list required">
                {formData.features.map((feature, index) => {
                    return (
                        <div key={feature.name}>
                            <label htmlFor={feature.name}>{feature.name}</label>
                            <input
                                type="checkbox"
                                className="check-list-item required"
                                name={feature.name}
                                checked={feature.checked}
                                onChange={(featuresChangeEvent) => handleChange(featuresChangeEvent, index, "features")}
                                id={feature.name}
                            />
                            <br />
                        </div>
                    )
                })}
            </div>
            <br />

            <h5>Addresses</h5>
            <br />
            <div className="address-list required">
                {formData.addresses.map((address, index) =>
                    <div key={address.name}>
                        <label htmlFor={address.name}>{address.name} : </label>
                        <input
                            type="text"
                            className="address-list-item required"
                            name="addresses"
                            value={address.value}
                            onChange={(addressChangeEvent) => handleChange(addressChangeEvent, index, "addresses")}
                            id={address.name}
                        />
                        <br />
                    </div>
                )}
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