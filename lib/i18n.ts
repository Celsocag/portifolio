export const languages = {
  "pt-BR": "Português",
  en: "English",
} as const

export type Language = keyof typeof languages

export const translations = {
  "pt-BR": {
    // Navigation
    home: "Início",
    contact: "Contato",

    // Hero Section
    heroTitle: "Olá, eu sou",
    heroDescription:
      "Um desenvolvedor frontend apaixonado por criar experiências web bonitas, funcionais e intuitivas para o usuário.",
    viewMyWork: "Ver Meu Trabalho",
    getInTouch: "Entre em Contato",

    // About Section
    aboutTitle: "Sobre Mim",
    aboutDescription:
      "Desenvolvedor front-end com mais de 6 anos de experiência, especializado em Angular e TypeScript, com atuação recente no setor bancário. Na F1RST Digital Services, participei da migração do Internet Banking legado para a nova plataforma mobile, desenvolvendo em Angular as telas que rodam em WebView no app e são usadas por milhões de clientes. Nesse projeto, trabalhei com rastreamento de eventos no Google Analytics, acessibilidade (ARIA) e testes unitários e E2E para iOS e Android. Hoje desenvolvo e mantenho aplicações e pacotes internos reutilizados por outros produtos da empresa. Antes disso, atuei no time de Tecnologia do BTG Pactual, desenvolvi sites e campanhas digitais para marcas como Nike e Jequiti em uma agência e fui o único desenvolvedor front-end de um e-commerce, onde otimizei performance, acessibilidade e SEO com Lighthouse. No dia a dia, uso ferramentas de IA como Devin e GitHub Copilot para acelerar as entregas.",
    cleanCode: "Código Limpo",
    cleanCodeDesc: "Escrevendo código sustentável, escalável e eficiente.",
   accessibility: "Acessibilidade",
    accessibilityDesc: "Garantia de acesso para todos: WCAG, navegação por teclado e leitores de tela.",
    responsive: "Responsivo",
    responsiveDesc: "Construindo aplicações que funcionam em todos os dispositivos.",
    performance: "Performance",
    performanceDesc: "Otimizando para velocidade e experiência do usuário.",

    // Experience Section
    experienceTitle: "Experiência Profissional",
    experienceDescription: "Minha jornada na indústria de tecnologia",

    // Skills Section
    skillsTitle: "Habilidades & Tecnologias",
    skillsDescription: "Tecnologias com as quais trabalho diariamente",

    // Projects Section
    projectsTitle: "Projetos",
    projectsDescription: "Projetos para Aprimoramento Técnico",
    recipeApp: "Receitas IA",
    recipeAppDesc:
      "Um aplicativo simples e interativo que utiliza inteligência artificial para criar receitas com base nos ingredientes que você já tem em casa. Basta adicionar os itens à sua lista e o app gera uma receita personalizada usando IA via Hugging Face.",
    formsTitle: "Suíte de Formulários Interativos",
    formsDesc:
      "Coleção abrangente de formulários com validação, múltiplos tipos de entrada e design responsivo. Inclui formulários de contato, pesquisa e registro.",
    angularFullstack: "Angular Fullstack",
    angularFullstackDesc:
      "Desenvolvendo uma aplicação Angular fullstack do zero (Em andamento...)",
    dashboardTitle: "Dashboard de Gerenciamento de Tarefas",
    dashboardDesc:
      "Interface de dashboard moderna com visualização de dados, tabelas responsivas e componentes interativos para gerenciamento de projetos.",
    code: "Código",
    demo: "Demo",

    // Contact Section
    contactTitle: "Vamos Trabalhar Juntos",
    contactDescription:
      "Estou sempre interessado em novas oportunidades e projetos empolgantes. Sinta-se à vontade para entrar em contato através de qualquer um dos canais abaixo.",
    email: "Email",
    phone: "Whatsapp",
    linkedin: "LinkedIn",
    connectWithMe: "Conecte-se comigo",
    github: "GitHub",
    viewMyCode: "Ver meu código",
    responseTime: "Normalmente respondo em até 24 horas. Ansioso para ouvir de você!",

    // Footer
    footerDescription: "Desenvolvedor Frontend apaixonado por criar experiências web bonitas e funcionais.",
    quickLinks: "Links Rápidos",
    projects: "Projetos",
    connect: "Conectar",
    allRightsReserved: "Todos os direitos reservados.",

    // Accessibility
    toggleDarkMode: "Alternar modo escuro",
    toggleLanguage: "Alternar idioma",
    mainNavigation: "Navegação principal",
    skipToContent: "Pular para o conteúdo",

    // Meta
    metaDescription:
      "Portfólio de Celso Gonçalves, um desenvolvedor frontend apaixonado por criar experiências web bonitas, funcionais e intuitivas para o usuário.",
    metaKeywords: "desenvolvedor frontend, React, Next.js, JavaScript, TypeScript, desenvolvimento web",
  },
  en: {
    // Navigation
    home: "Home",
    contact: "Contact",

    // Hero Section
    heroTitle: "Hi, I'm",
    heroDescription:
      "A passionate frontend developer who loves creating beautiful, functional, and user-friendly web experiences.",
    viewMyWork: "View My Work",
    getInTouch: "Get In Touch",

    // About Section
    aboutTitle: "About Me",
    aboutDescription:
      "Front-end developer with over 6 years of experience, specialized in Angular and TypeScript, with recent experience in the banking sector. At F1RST Digital Services, I took part in the migration of the legacy Internet Banking to the new mobile platform, developing in Angular the screens that run in a WebView inside the app and are used by millions of customers. In this project, I worked with event tracking in Google Analytics, accessibility (ARIA), and unit and E2E tests for iOS and Android. Today I develop and maintain internal applications and packages reused by other products across the company. Before that, I worked on BTG Pactual's Technology team, developed websites and digital campaigns for brands such as Nike and Jequiti at a digital agency, and was the sole front-end developer of an e-commerce platform, where I optimized performance, accessibility, and SEO with Lighthouse. In my day-to-day work, I use AI tools such as Devin and GitHub Copilot to speed up delivery.",
    cleanCode: "Clean Code",
    cleanCodeDesc: "Writing maintainable, scalable, and efficient code.",
    accessibility: "Accessibility",
    accessibilityDesc: "Ensuring accessibility: WCAG, keyboard navigation and screen-reader support.",
    responsive: "Responsive",
    responsiveDesc: "Building applications that work on all devices.",
    performance: "Performance",
    performanceDesc: "Optimizing for speed and user experience.",

    // Experience Section
    experienceTitle: "Professional Experience",
    experienceDescription: "My journey in the tech industry",

    // Skills Section
    skillsTitle: "Skills & Technologies",
    skillsDescription: "Technologies I work with on a daily basis",

    // Projects Section
    projectsTitle: "Projects",
    projectsDescription: "Skill-Building Projects",
    recipeApp: "AI Recipes",
    recipeAppDesc:
      "A simple and interactive app that uses artificial intelligence to create recipes based on the ingredients you already have at home. Just add the items to your list, and the app generates a personalized recipe using AI via Hugging Face.",
    formsTitle: "Interactive Form Suite",
    formsDesc:
      "Comprehensive form collection with validation, multiple input types, and responsive design. Includes contact, survey, and registration forms.",
    angularFullstack: "Angular fullstack",
    angularFullstackDesc:
      "Angular fullstack app from the start(WIP)",
    dashboardTitle: "Task Management Dashboard",
    dashboardDesc:
      "Modern dashboard interface with data visualization, responsive tables, and interactive components for project management.",
    code: "Code",
    demo: "Demo",

    // Contact Section
    contactTitle: "Let's Work Together",
    contactDescription:
      "I'm always interested in new opportunities and exciting projects. Feel free to reach out through any of the channels below.",
    email: "Email",
    phone: "Phone",
    linkedin: "LinkedIn",
    connectWithMe: "Connect with me",
    github: "GitHub",
    viewMyCode: "View my code",
    responseTime: "I typically respond within 24 hours. Looking forward to hearing from you!",

    // Footer
    footerDescription: "Frontend Developer passionate about creating beautiful and functional web experiences.",
    quickLinks: "Quick Links",
    projects: "Projects",
    connect: "Connect",
    allRightsReserved: "All rights reserved.",

    // Accessibility
    toggleDarkMode: "Toggle dark mode",
    toggleLanguage: "Toggle language",
    mainNavigation: "Main navigation",
    skipToContent: "Skip to content",

    // Meta
    metaDescription:
      "Portfolio of Celso Gonçalves, a passionate frontend developer specializing in React, Next.js, and modern web technologies.",
    metaKeywords: "frontend developer, React, Next.js, JavaScript, TypeScript, web development",
  },
}

export function getTranslation(language: Language, key: keyof (typeof translations)["pt-BR"]) {
  const t = (translations as any)[language]?.[key]
  return t ?? (translations as any)["pt-BR"][key]
}
