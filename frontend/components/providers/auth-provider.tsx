"use client"

import React, { createContext, useContext, useEffect, useState } from 'react'

interface User {
  id: string
  email: string
  name: string
  role: string
  account_id: string
}

interface AuthContextType {
  user: User | null
  loading: boolean
  login: (email: string, password: string) => Promise<void>
  logout: () => Promise<void>
  refreshToken: () => Promise<void>
}

const AuthContext = createContext<AuthContextType | undefined>(undefined)

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null)
  const [loading, setLoading] = useState(true)

  // Check for existing session on mount
  useEffect(() => {
    checkAuth()
  }, [])

  const checkAuth = async () => {
    try {
      // TODO: Implement actual auth check
      // const response = await fetch('/api/auth/me')
      // if (response.ok) {
      //   const userData = await response.json()
      //   setUser(userData)
      // }
      setLoading(false)
    } catch (error) {
      console.error('Auth check failed:', error)
      setLoading(false)
    }
  }

  const login = async (email: string, password: string) => {
    try {
      setLoading(true)
      // TODO: Implement actual login
      // const response = await fetch('/api/auth/login', {
      //   method: 'POST',
      //   headers: { 'Content-Type': 'application/json' },
      //   body: JSON.stringify({ email, password })
      // })
      // if (response.ok) {
      //   const data = await response.json()
      //   setUser(data.user)
      // } else {
      //   throw new Error('Login failed')
      // }
      
      // Mock login for now
      setUser({
        id: 'user_123',
        email,
        name: 'John Doe',
        role: 'planner',
        account_id: 'account_456'
      })
    } catch (error) {
      console.error('Login failed:', error)
      throw error
    } finally {
      setLoading(false)
    }
  }

  const logout = async () => {
    try {
      // TODO: Implement actual logout
      // await fetch('/api/auth/logout', { method: 'POST' })
      setUser(null)
    } catch (error) {
      console.error('Logout failed:', error)
    }
  }

  const refreshToken = async () => {
    try {
      // TODO: Implement token refresh
      // const response = await fetch('/api/auth/refresh', { method: 'POST' })
      // if (response.ok) {
      //   const data = await response.json()
      //   setUser(data.user)
      // }
    } catch (error) {
      console.error('Token refresh failed:', error)
      setUser(null)
    }
  }

  const value = {
    user,
    loading,
    login,
    logout,
    refreshToken
  }

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  const context = useContext(AuthContext)
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider')
  }
  return context
}
