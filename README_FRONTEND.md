# FreightPilot IQ Frontend

The Next.js 14 frontend application for FreightPilot IQ - AI Logistics Command Center.

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ 
- npm or yarn
- Backend API running (see backend README)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-intelligent-logistics-management-system/frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Set up environment variables**
   ```bash
   cp env.example .env.local
   ```
   
   Edit `.env.local` and configure:
   - `NEXT_PUBLIC_API_URL` - Backend API URL
   - `NEXT_PUBLIC_MAPBOX_TOKEN` - Mapbox API token
   - Other required environment variables

4. **Start development server**
   ```bash
   npm run dev
   ```

5. **Open your browser**
   Navigate to [http://localhost:3000](http://localhost:3000)

## 📁 Project Structure

```
frontend/
├── app/                     # Next.js 14 App Router
│   ├── (auth)/             # Authentication routes
│   ├── (dashboard)/        # Protected dashboard routes
│   ├── globals.css         # Global styles
│   ├── layout.tsx          # Root layout
│   └── page.tsx            # Landing page
├── components/             # React components
│   ├── ui/                 # Reusable UI components
│   ├── features/           # Feature-specific components
│   ├── layout/             # Layout components
│   └── common/             # Common utility components
├── lib/                    # Utility libraries
├── hooks/                  # Custom React hooks
├── types/                  # TypeScript type definitions
└── public/                 # Static assets
```

## 🛠️ Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint
- `npm run type-check` - Run TypeScript type checking
- `npm test` - Run tests
- `npm run test:e2e` - Run end-to-end tests

## 🎨 Design System

### Colors
- **Primary**: Blue (#3B82F6)
- **Success**: Green (#10B981)
- **Warning**: Yellow (#F59E0B)
- **Error**: Red (#EF4444)

### Status Colors
- **Planned**: Gray (#6B7280)
- **Active**: Blue (#3B82F6)
- **Completed**: Green (#10B981)
- **Delayed**: Yellow (#F59E0B)
- **Exception**: Red (#EF4444)

### Typography
- **Font Family**: Inter
- **Monospace**: JetBrains Mono

## 🔧 Development

### Component Guidelines
1. Use TypeScript for all components
2. Implement proper prop interfaces
3. Add JSDoc comments for complex components
4. Use React.memo for performance optimization
5. Implement proper error boundaries

### State Management
- **Global State**: Zustand
- **Server State**: React Query
- **Local State**: React useState/useReducer

### API Integration
- Use the API client in `lib/api.ts`
- Implement proper error handling
- Use React Query for caching
- Implement loading and error states

### WebSocket Integration
- Use the WebSocket client in `lib/websocket.ts`
- Subscribe to real-time updates for:
  - Shipment status changes
  - Route updates
  - Exception alerts
  - Vehicle positions

## 🗺️ Maps Integration

The application uses Mapbox GL JS for interactive maps:

1. **Get a Mapbox token** from [mapbox.com](https://mapbox.com)
2. **Add the token** to your `.env.local`:
   ```
   NEXT_PUBLIC_MAPBOX_TOKEN=your_token_here
   ```
3. **Use map components** from `components/features/maps/`

## 🔐 Authentication

The frontend integrates with the backend JWT authentication:

1. **Login flow** - User credentials → JWT tokens
2. **Token storage** - Secure HTTP-only cookies
3. **Token refresh** - Automatic refresh before expiration
4. **Protected routes** - Route groups with authentication guards

## 📱 Responsive Design

The application is fully responsive with:
- Mobile-first design approach
- Breakpoints: sm (640px), md (768px), lg (1024px), xl (1280px)
- Touch-friendly interactions
- Optimized for tablets and mobile devices

## ♿ Accessibility

Follows WCAG 2.1 AA guidelines:
- Proper ARIA labels
- Keyboard navigation
- Screen reader support
- High contrast mode support
- Focus management

## 🧪 Testing

### Unit Tests
```bash
npm test
```

### End-to-End Tests
```bash
npm run test:e2e
```

### Testing Guidelines
1. Test component behavior, not implementation
2. Use React Testing Library
3. Mock external dependencies
4. Test accessibility features
5. Test error states and edge cases

## 📦 Build and Deployment

### Production Build
```bash
npm run build
```

### Environment Variables for Production
- Set all `NEXT_PUBLIC_*` variables
- Configure API endpoints
- Set up monitoring and analytics

### Deployment Platforms
- **Vercel** (recommended)
- **Netlify**
- **AWS Amplify**
- **Self-hosted**

## 🔍 Performance

### Optimization Techniques
1. **Code Splitting** - Automatic with Next.js
2. **Image Optimization** - Next.js Image component
3. **Bundle Analysis** - Use `@next/bundle-analyzer`
4. **Caching** - React Query + browser caching
5. **Lazy Loading** - Dynamic imports for heavy components

### Performance Targets
- **First Contentful Paint**: < 1.5s
- **Largest Contentful Paint**: < 2.5s
- **Cumulative Layout Shift**: < 0.1
- **First Input Delay**: < 100ms

## 🐛 Troubleshooting

### Common Issues

1. **API Connection Errors**
   - Check `NEXT_PUBLIC_API_URL` in `.env.local`
   - Ensure backend is running
   - Check CORS configuration

2. **Map Not Loading**
   - Verify `NEXT_PUBLIC_MAPBOX_TOKEN`
   - Check browser console for errors
   - Ensure token has proper permissions

3. **Build Errors**
   - Clear `.next` directory
   - Check TypeScript errors
   - Verify all dependencies are installed

4. **WebSocket Connection Issues**
   - Check `NEXT_PUBLIC_WS_URL`
   - Verify backend WebSocket endpoint
   - Check network connectivity

## 📚 Resources

- [Next.js Documentation](https://nextjs.org/docs)
- [React Documentation](https://react.dev)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [TypeScript Documentation](https://www.typescriptlang.org/docs)
- [shadcn/ui Components](https://ui.shadcn.com)

## 🤝 Contributing

1. Follow the coding standards
2. Write tests for new features
3. Update documentation
4. Use conventional commits
5. Create pull requests for changes

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
1. Check the documentation in `docs/`
2. Review the backend README
3. Open an issue on GitHub
4. Contact the development team
