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
      "Desenvolvedor Front-end Sênior | Angular | TypeScript | React",
    downloadCV: "Baixar Currículo (PDF)",
    getInTouch: "Entre em Contato",

    // About Section
    aboutTitle: "Sobre Mim",
    aboutHighlights: "Diferenciais",
    aboutDescription:
      "Sou desenvolvedor front-end com mais de 6 anos de experiência na construção de aplicações web usando diversas tecnologias. Comprometido com uma arquitetura de código limpa e escalável, focando em soluções simples e eficientes.",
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


    // Contact Section
    contactTitle: "Vamos Trabalhar Juntos",
    contactDescription:
      "Entre em contato através de qualquer um dos canais abaixo.",
    email: "Email",
    openMenu: "Abrir menu",
    closeMenu: "Fechar menu",
    showMore: "Ver mais",
    showLess: "Ver menos",
    skillsFrontEnd: "Front-end",
    skillsQuality: "Qualidade, acessibilidade e métricas",
    skillsTools: "APIs, back-end e ferramentas",
    phone: "WhatsApp",
    whatsappMessage: "Olá, Celso! Vi seu portfólio e gostaria de conversar.",
    whatsappAria: "Enviar mensagem no WhatsApp",
    whatsappCta: "Envie uma mensagem",
    emailCta: "Envie um e-mail",
    emailAria: "Enviar e-mail",
    linkedin: "LinkedIn",
    connectWithMe: "Conecte-se comigo",
    github: "GitHub",
    viewMyCode: "Ver meu código",
    responseTime: "Normalmente respondo em até 24 horas. Ansioso para ouvir de você!",

    // Footer
    footerDescription: "Desenvolvedor Front-end Sênior | Angular | TypeScript | React",
    quickLinks: "Links Rápidos",
    connect: "Conectar",
    allRightsReserved: "Todos os direitos reservados.",

    // Accessibility
    toggleDarkMode: "Alternar modo escuro",
    toggleLanguage: "Alternar idioma",
    mainNavigation: "Navegação principal",
    skipToContent: "Pular para o conteúdo",

    // Meta
    metaDescription:
      "Portfólio de Celso Gonçalves, desenvolvedor front-end sênior especializado em Angular e TypeScript.",
    metaKeywords: "desenvolvedor front-end sênior, Angular, TypeScript, RxJS, JavaScript, acessibilidade, desenvolvimento web",
  },
  en: {
    // Navigation
    home: "Home",
    contact: "Contact",

    // Hero Section
    heroTitle: "Hi, I'm",
    heroDescription:
      "Senior Front-End Developer | Angular | TypeScript | React",
    downloadCV: "Download Resume (PDF)",
    getInTouch: "Get In Touch",

    // About Section
    aboutTitle: "About Me",
    aboutHighlights: "Highlights",
    aboutDescription:
      "I am a front-end developer with over 6 years of experience building web applications using various technologies. Committed to clean and scalable code architecture, focusing on simple and efficient solutions.",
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


    // Contact Section
    contactTitle: "Let's Work Together",
    contactDescription:
      "Get in touch through any of the channels below.",
    email: "Email",
    openMenu: "Open menu",
    closeMenu: "Close menu",
    showMore: "Show more",
    showLess: "Show less",
    skillsFrontEnd: "Front-end",
    skillsQuality: "Quality, accessibility & analytics",
    skillsTools: "APIs, back-end & tools",
    phone: "WhatsApp",
    whatsappMessage: "Hi Celso! I saw your portfolio and would like to talk.",
    whatsappAria: "Send a message on WhatsApp",
    whatsappCta: "Send a message",
    emailCta: "Send an email",
    emailAria: "Send an email",
    linkedin: "LinkedIn",
    connectWithMe: "Connect with me",
    github: "GitHub",
    viewMyCode: "View my code",
    responseTime: "I typically respond within 24 hours. Looking forward to hearing from you!",

    // Footer
    footerDescription: "Senior Front-End Developer | Angular | TypeScript | React",
    quickLinks: "Quick Links",
    connect: "Connect",
    allRightsReserved: "All rights reserved.",

    // Accessibility
    toggleDarkMode: "Toggle dark mode",
    toggleLanguage: "Toggle language",
    mainNavigation: "Main navigation",
    skipToContent: "Skip to content",

    // Meta
    metaDescription:
      "Portfolio of Celso Gonçalves, a senior front-end developer specialized in Angular and TypeScript.",
    metaKeywords: "senior front-end developer, Angular, TypeScript, RxJS, JavaScript, accessibility, web development",
  },
}

export function getTranslation(language: Language, key: keyof (typeof translations)["pt-BR"]) {
  const t = (translations as any)[language]?.[key]
  return t ?? (translations as any)["pt-BR"][key]
}
