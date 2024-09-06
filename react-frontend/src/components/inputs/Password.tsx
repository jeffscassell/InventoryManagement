import React from 'react'



interface Props {
    id: string,
    label: string,
    value: string,
    required: boolean,
    handleChange: React.FormEvent
}

export default function Password(props: Props) {
    
  return (
    <div className="form--password">
        <label htmlFor={props.id}>{props.label}</label>
                <br />
                <input
                    type="password"
                    required={props.required}
                    className=""
                    name={props.id}
                    value={props.value}
                    onChange={props.handleChange}
                    id={props.id}
                />
    </div>
  )
}
