import React from 'react'



interface Props {
  id: string,
  label: string,
  value: string,
  handleChange: React.ChangeEventHandler,
  required?: boolean,
  autoComplete?: string
}

export default function Password(props: Props) {

    const { required, autoComplete: autoComplete } = {
        required: false,
        autoComplete: "on",
        ...props
    }
    
  return (
    <div className="form--password">
        <label htmlFor={props.id}>{props.label}</label>
                <br />
                <input
                    type="password"
                    required={required}
                    autoComplete={autoComplete}
                    className=""
                    name={props.id}
                    value={props.value}
                    onChange={props.handleChange}
                    id={props.id}
                />
    </div>
  )
}
