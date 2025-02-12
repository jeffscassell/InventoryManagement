import React from 'react'



interface Props {
    id: string,
    label: string,
    checked: boolean,
    onChange: React.ChangeEventHandler,
    required?: boolean,
    disabled?: boolean
}

export default function Checkbox(props: Props) {

    const { required, disabled } = {
        required: false,
        disabled: false,
        ...props
    }

    return (
        <div className="custom-checkbox">
            <input
                type="checkbox"
                id={props.id}
                checked={props.checked}
                onChange={props.onChange}
                name={props.id}
                required={required}
                disabled={disabled}
            />
            <label htmlFor={props.id} style={{ marginLeft: "5px" }}>
                {props.label}
            </label>
        </div>
    )
}
