import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'

// Import providers and components
import { ThemeProvider } from '@/components/providers/theme-provider'
import { Toaster } from '@/components/ui/toaster'
import { AuthProvider } from '@/components/providers/auth-provider'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
  title: 'FreightPilot IQ - AI Logistics Command Center',
  description: 'The AI Logistics Command Center for Real-Time, Profitable, On-Time Operations. Predict. Orchestrate. Deliver.',
  keywords: 'logistics, AI, supply chain, transportation, route optimization, real-time tracking',
  authors: [{ name: 'FreightPilot IQ Team' }],
  creator: 'FreightPilot IQ',
  publisher: 'FreightPilot IQ',
  formatDetection: {
    email: false,
    address: false,
    telephone: false,
  },
  metadataBase: new URL(process.env.NEXT_PUBLIC_APP_URL || 'http://localhost:3000'),
  openGraph: {
    type: 'website',
    locale: 'en_US',
    url: '/',
    title: 'FreightPilot IQ - AI Logistics Command Center',
    description: 'The AI Logistics Command Center for Real-Time, Profitable, On-Time Operations',
    siteName: 'FreightPilot IQ',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'FreightPilot IQ - AI Logistics Command Center',
    description: 'The AI Logistics Command Center for Real-Time, Profitable, On-Time Operations',
  },
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
      'max-video-preview': -1,
      'max-image-preview': 'large',
      'max-snippet': -1,
    },
  },
  verification: {
    google: process.env.GOOGLE_SITE_VERIFICATION,
  },
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <head>
        {/* Preconnect to external domains for performance */}
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        <link rel="preconnect" href="https://api.mapbox.com" />
        
        {/* Favicon and app icons */}
        <link rel="icon" href="/favicon.ico" />
        <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
        <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png" />
        <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png" />
        <link rel="manifest" href="/site.webmanifest" />
        
        {/* Security headers */}
        <meta httpEquiv="X-Content-Type-Options" content="nosniff" />
        <meta httpEquiv="X-Frame-Options" content="DENY" />
        <meta httpEquiv="X-XSS-Protection" content="1; mode=block" />
        <meta name="referrer" content="origin-when-cross-origin" />
      </head>
      <body className={inter.className}>
        {/* Theme provider for dark/light mode */}
        <ThemeProvider
          attribute="class"
          defaultTheme="system"
          enableSystem
          disableTransitionOnChange
        >
          {/* Authentication provider */}
          <AuthProvider>
            {/* Main application content */}
            <main className="min-h-screen bg-background">
              {children}
            </main>
            
            {/* Toast notifications */}
            <Toaster />
          </AuthProvider>
        </ThemeProvider>
      </body>
    </html>
  )
}
