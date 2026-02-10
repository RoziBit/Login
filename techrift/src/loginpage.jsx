import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { apiPost } from './api'
import './loginpage.css'

export default function LoginPage() {
    const [formData, setFormData] = useState({
        email: '',
        password: '',
        remember: false
    })
    const [errors, setErrors] = useState({})
    const [backendError, setBackendError] = useState('')
    const navigate = useNavigate()

    const handleChange = (e) => {
        const { name, value, type, checked } = e.target
        setFormData(prev => ({
            ...prev,
            [name]: type === 'checkbox' ? checked : value
        }))
    }

    const validate = () => {
        const newErrors = {}
        if (!formData.email.trim()) {
            newErrors.email = 'Email is required'
        } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email)) {
            newErrors.email = 'Please enter a valid email'
        }
        if (!formData.password) {
            newErrors.password = 'Password is required'
        }
        return newErrors
    }

    const handleSubmit = async (e) => {
        e.preventDefault()
        const newErrors = validate()
        setBackendError('')
        if (Object.keys(newErrors).length === 0) {
            try {
                await apiPost('/login', {
                    email: formData.email,
                    password: formData.password
                })
                navigate('/homepage')
            } catch (err) {
                setBackendError(err.message || 'Cannot connect to server')
                console.error(err)
            }
        } else {
            setErrors(newErrors)
        }
    }

    return (
        <div className="login-container">
            <div className="login-box">
                <h1>Welcome back</h1>
                <p className="subtitle">Log in to your TechRift account</p>

                <form onSubmit={handleSubmit}>
                    <div className="form-group">
                        <label htmlFor="email">Email Address</label>
                        <input
                            type="email"
                            id="email"
                            name="email"
                            value={formData.email}
                            onChange={handleChange}
                            className={errors.email ? 'error' : ''}
                            placeholder="you@example.com"
                        />
                        {errors.email && <span className="error-text">{errors.email}</span>}
                    </div>

                    <div className="form-group">
                        <label htmlFor="password">Password</label>
                        <input
                            type="password"
                            id="password"
                            name="password"
                            value={formData.password}
                            onChange={handleChange}
                            className={errors.password ? 'error' : ''}
                            placeholder="••••••••"
                        />
                        {errors.password && <span className="error-text">{errors.password}</span>}
                    </div>

                    <div className="form-group checkbox">
                        <input
                            type="checkbox"
                            id="remember"
                            name="remember"
                            checked={formData.remember}
                            onChange={handleChange}
                        />
                        <label htmlFor="remember">Remember me</label>
                    </div>

                    {backendError && <div className="error-text">{backendError}</div>}

                    <button type="submit" className="submit-btn">Log-in</button>
                </form>

                <p className="login-link">
                    Don't have an account? <Link to="/signup">Create one</Link>
                </p>
            </div>
        </div>
    )
}
