import html, sys, pathlib

OUT = pathlib.Path(sys.argv[1])
E = html.escape

CSS = """
@page { size: A4; margin: 15mm 17mm 14mm 17mm; }
* { box-sizing: border-box; }
body { font-family: Arial, Helvetica, sans-serif; font-size: 10pt; line-height: 1.38; color: #1d1d1f; margin: 0; }
h1 { font-size: 21pt; margin: 0; letter-spacing: .2px; color: #111; }
.headline { font-size: 11.5pt; font-weight: bold; color: #1f4e79; margin: 2px 0 5px; }
.contact { font-size: 9.3pt; color: #333; }
.contact a { color: #333; text-decoration: none; }
h2 { font-size: 10.5pt; text-transform: uppercase; letter-spacing: .8px; color: #1f4e79;
     border-bottom: 1.2px solid #1f4e79; padding-bottom: 2px; margin: 13px 0 6px; }
p { margin: 0 0 4px; }
.job { margin-bottom: 9px; break-inside: avoid; }
.job-head { display: flex; justify-content: space-between; align-items: baseline; gap: 12px; }
.role { font-weight: bold; font-size: 10.4pt; }
.dates { font-size: 9.3pt; color: #444; white-space: nowrap; }
.company { font-size: 9.6pt; color: #333; margin-bottom: 3px; }
ul { margin: 2px 0 0 0; padding-left: 15px; }
li { margin: 0 0 2.5px; }
.tech { font-size: 9.3pt; color: #333; margin-top: 3px; }
.skills p { margin-bottom: 3px; }
.edu p { margin-bottom: 3px; }
"""

def job(j):
    items = "".join(f"<li>{E(b)}</li>" for b in j["bullets"])
    intro = f"<p>{E(j['intro'])}</p>" if j.get("intro") else ""
    tech = f"<div class='tech'><b>{E(j['tech_label'])}:</b> {E(j['tech'])}</div>" if j.get("tech") else ""
    ul = f"<ul>{items}</ul>" if items else ""
    return (f"<div class='job'><div class='job-head'><span class='role'>{E(j['role'])}</span>"
            f"<span class='dates'>{E(j['dates'])}</span></div>"
            f"<div class='company'>{E(j['company'])}</div>{intro}{ul}{tech}</div>")

def render(d):
    c = d["contact"]
    contact = " &nbsp;|&nbsp; ".join(c[:3]) + "<br>" + " &nbsp;|&nbsp; ".join(c[3:])
    skills = "".join(f"<p><b>{E(k)}:</b> {E(v)}</p>" for k, v in d["skills"])
    edu = "".join(f"<p><b>{E(a)}</b> — {E(b)} · {E(cc)}</p>" for a, b, cc in d["edu"])
    langs = " &nbsp;·&nbsp; ".join(E(x) for x in d["langs"])
    certs = "".join(f"<li>{E(x)}</li>" for x in d["certs"])
    jobs = "".join(job(j) for j in d["jobs"])
    s = d["sec"]
    return f"""<!DOCTYPE html><html lang="{d['lang']}"><head><meta charset="utf-8">
<title>{E(d['title'])}</title><style>{CSS}</style></head><body>
<h1>Celso Gonçalves</h1>
<div class="headline">{E(d['headline'])}</div>
<div class="contact">{contact}</div>
<h2>{s[0]}</h2><p>{E(d['summary'])}</p>
<h2>{s[1]}</h2>{jobs}
<h2>{s[2]}</h2><div class="skills">{skills}</div>
<h2>{s[3]}</h2><div class="edu">{edu}</div>
<h2>{s[4]}</h2><p>{langs}</p>
<h2>{s[5]}</h2><ul>{certs}</ul>
</body></html>"""

LI = '<a href="https://www.linkedin.com/in/celso-gon%C3%A7alves">linkedin.com/in/celso-gonçalves</a>'
GH = '<a href="https://github.com/Celsocag">github.com/Celsocag</a>'
PF = '<a href="https://www.celsogoncalves.dev.br">celsogoncalves.dev.br</a>'
MAIL = '<a href="mailto:celsoalbugo@gmail.com">celsoalbugo@gmail.com</a>'

PT = dict(
    lang="pt-BR", title="Currículo — Celso Gonçalves",
    headline="Desenvolvedor Front-End Sênior | Angular | TypeScript | React",
    contact=["São Paulo, SP", MAIL, "+55 11 97828-3108", LI, GH, PF],
    sec=["Resumo", "Experiência Profissional", "Competências Técnicas", "Formação Acadêmica", "Idiomas", "Certificações"],
    summary='Desenvolvedor Front-End Sênior com mais de 6 anos de experiência na construção de aplicações web de alta performance com Angular, TypeScript e React, atualmente no setor bancário em larga escala. Habilidade comprovada para arquitetar e modernizar sistemas legados complexos, entregando soluções de UI/UX escaláveis e centradas no usuário. Entusiasta de arquitetura limpa, princípios SOLID, reusabilidade de componentes (Design Systems) e Otimização de Performance Web (WPO). Apaixonado por aprendizado contínuo, resolução de problemas e por contribuir para equipes ágeis e multifuncionais para impulsionar produtos digitais inovadores.',
    jobs=[
        dict(role="Desenvolvedor Front-End Sênior", dates="out/2025 – o momento",
             company="act digital · alocado na F1RST Digital Services",
             bullets=[
                 "Participei da migração do Internet Banking legado para a nova plataforma mobile, desenvolvendo em Angular/TypeScript as novas telas que rodam em WebView dentro do app e são usadas por milhões de clientes.",
                 "Implementei o rastreamento de eventos e do comportamento de usuários no Google Analytics, com relatórios em tempo real para iOS e Android.",
                 "Cuidei da acessibilidade das telas (WCAG/ARIA) e desenvolvi testes unitários (Jasmine/Karma, Jest) e E2E (Appium) nas duas plataformas.",
                 "Desenvolvo e mantenho aplicações e pacotes internos que outros produtos da F1RST reutilizam.",
                 "Uso ferramentas de IA, como Devin e GitHub Copilot, para acelerar as entregas sem perder qualidade.",
             ]),
        dict(role="Desenvolvedor Front-End Sênior II", dates="jul/2025 – out/2025",
             company="Geração TI Desenvolvimento e Consultoria · alocado no BTG Pactual · São Paulo, SP",
             bullets=[
                 "Desenvolvimento e manutenção de aplicações web com Angular no time de Tecnologia do BTG Pactual, aplicando Clean Code, componentização e design responsivo.",
                 "Atuação em arquitetura de soluções escaláveis, resolução de problemas complexos de layout e garantia de qualidade com testes unitários.",
                 "Participação em cerimônias ágeis e versionamento de código com Git.",
             ]),
        dict(role="Desenvolvedor Web Front-End", dates="nov/2021 – fev/2025",
             company="Think4 (agência de marketing digital) · São Paulo, SP · Remoto",
             bullets=[
                 "Desenvolvi sites, hotsites e campanhas digitais para clientes como Nike e Jequiti, com foco em performance, responsividade e experiência do usuário.",
                 "Refatorei sistemas legados, modernizando interfaces e aplicando boas práticas de usabilidade e acessibilidade.",
                 "Criei componentes dinâmicos reutilizáveis com HTML, CSS e JavaScript e integrei APIs REST para consumo de dados em tempo real.",
                 "Criei automações com Gulp para otimizar o processo de desenvolvimento.",
                 "Utilizei Git no fluxo de pull requests e feature branches e colaborei com a equipe de design nas entregas.",
                 "Realizei ajustes em banco de dados MSSQL (consultas, alterações e modelagens básicas) de apoio ao front-end.",
             ]),
        dict(role="Desenvolvedor Front-End", dates="nov/2020 – nov/2021",
             company="Exclusiva Sex Shop (e-commerce) · São Paulo, SP",
             intro="Único desenvolvedor front-end no projeto do e-commerce de uma das maiores redes do segmento no Brasil.",
             bullets=[
                 "Desenvolvi e mantive interfaces responsivas com Angular, HTML5, CSS3 (SASS), Bootstrap e Material Design, a partir dos layouts da equipe de design.",
                 "Implementei componentes reutilizáveis e lógica de exibição dinâmica com TypeScript e Angular.",
                 "Integrei APIs RESTful, estruturando o consumo de dados com services e observables (RxJS).",
                 "Criei landing pages promocionais com foco em usabilidade e taxa de conversão.",
                 "Analisei e otimizei a performance com Lighthouse, melhorando tempo de carregamento, acessibilidade e SEO.",
             ]),
        dict(role="Instrutor de Informática — Projeto Social de Inclusão Digital", dates="2015 – 2016",
             company="Fundação Municipal de Educação (FME) · Rio de Janeiro",
             bullets=["Aulas de informática básica para jovens e idosos e introdução à programação de jogos com Scratch."]),
    ],
    skills=[
        ("Front-End", "Angular (RxJS, NgRx, Angular Material), TypeScript, JavaScript (ES6+), React, HTML5, CSS3, SASS/SCSS, Bootstrap, Design Responsivo"),
        ("Arquitetura", "Micro-frontends, Arquitetura baseada em componentes, Design Systems, Clean Code, SOLID"),
        ("Testes e Qualidade", "Testes unitários (Jasmine, Karma, Jest), Testes E2E (Appium), ESLint, Husky, Code Review, Acessibilidade (WCAG/ARIA), Performance Web (Lighthouse)"),
        ("DevOps e Ferramentas", "Git (GitFlow), Pipelines de CI/CD, Docker, Gulp, Google Analytics, APIs REST, SQL Server"),
        ("Desenvolvimento assistido por IA", "GitHub Copilot, Devin"),
        ("Domínio", "Setor bancário, E-commerce"),
    ],
    edu=[
        ("Univesp", "Bacharelado em Tecnologia da Informação", "jul/2024 – ago/2026"),
        ("Centro Universitário UniCarioca", "Bacharelado em Ciência da Computação (incompleto)", "2018 – 2020"),
        ("E.T.E. Visconde de Mauá (FAETEC)", "Técnico em Eletromecânica", "2010 – 2013"),
    ],
    langs=["Português — nativo", "Inglês — C1 (EF SET 65/100, 2025) · cert.efset.org/pt/YLZUQ7"],
    certs=["EF SET English Certificate — C1 (65/100), mar/2025", "Desenvolvimento SPA com Angular", "Versionamento de código com Git e GitHub — DIO (2025)",
           "Microsoft SQL Server 2022: consultas avançadas", "Microsoft SQL Server 2022: conhecendo SQL",
           "Iniciando com ASP.NET Core"],
)

EN = dict(
    lang="en", title="Resume — Celso Gonçalves",
    headline="Senior Front-End Developer | Angular | TypeScript | React",
    contact=["São Paulo, Brazil", MAIL, "+55 11 97828-3108", LI, GH, PF],
    sec=["Summary", "Work Experience", "Technical Skills", "Education", "Languages", "Certifications"],
    summary='Senior Front-End Developer with 6+ years of experience building high-performance web applications with Angular, TypeScript and React, currently in banking at scale. Proven ability to architect and modernize complex legacy systems, delivering scalable, user-centered UI/UX solutions. Enthusiast of clean architecture, SOLID principles, component reusability (Design Systems), and Web Performance Optimization (WPO). Passionate about continuous learning, problem-solving, and contributing to agile, cross-functional teams to drive innovative digital products.',
    jobs=[
        dict(role="Senior Front-End Developer", dates="Oct 2025 – Present",
             company="act digital · assigned to F1RST Digital Services",
             bullets=[
                 "Took part in the migration of the legacy Internet Banking to the new mobile platform, developing in Angular/TypeScript the new screens that run in a WebView inside the app and are used by millions of customers.",
                 "Implemented event and user behavior tracking in Google Analytics, with real-time reports for iOS and Android.",
                 "Handled screen accessibility (WCAG/ARIA) and built unit (Jasmine/Karma, Jest) and E2E (Appium) tests for both platforms.",
                 "Develop and maintain internal applications and packages that other F1RST products reuse.",
                 "Use AI tools such as Devin and GitHub Copilot to speed up delivery without compromising quality.",
             ]),
        dict(role="Senior Front-End Developer II", dates="Jul 2025 – Oct 2025",
             company="Geração TI Desenvolvimento e Consultoria · assigned to BTG Pactual · São Paulo, Brazil",
             bullets=[
                 "Developed and maintained Angular web applications on BTG Pactual's Technology team, applying Clean Code, componentization, and responsive design.",
                 "Worked on scalable solution architecture, solved complex layout problems, and ensured quality through unit testing.",
                 "Took part in agile ceremonies and used Git for version control.",
             ]),
        dict(role="Front-End Web Developer", dates="Nov 2021 – Feb 2025",
             company="Think4 (digital marketing agency) · São Paulo, Brazil · Remote",
             bullets=[
                 "Developed websites, microsites, and digital campaigns for clients such as Nike and Jequiti, focusing on performance, responsiveness, and user experience.",
                 "Refactored legacy systems, modernizing interfaces and applying usability and accessibility best practices.",
                 "Built reusable dynamic components with HTML, CSS, and JavaScript and integrated REST APIs for real-time data consumption.",
                 "Created Gulp automations to optimize the development process.",
                 "Used Git with a pull request and feature branch workflow and collaborated with the design team on deliveries.",
                 "Made adjustments to MSSQL databases (queries, changes, and basic modeling) to support the front end.",
             ]),
        dict(role="Front-End Developer", dates="Nov 2020 – Nov 2021",
             company="Exclusiva Sex Shop (e-commerce) · São Paulo, Brazil",
             intro="Sole front-end developer on the e-commerce project of one of the largest chains in its segment in Brazil.",
             bullets=[
                 "Developed and maintained responsive interfaces with Angular, HTML5, CSS3 (SASS), Bootstrap, and Material Design, based on the design team's layouts.",
                 "Implemented reusable components and dynamic display logic with TypeScript and Angular.",
                 "Integrated RESTful APIs, structuring data consumption with services and observables (RxJS).",
                 "Created promotional landing pages focused on usability and conversion rate.",
                 "Analyzed and optimized performance with Lighthouse, improving load time, accessibility, and SEO.",
             ]),
        dict(role="IT Instructor — Digital Inclusion Social Project", dates="2015 – 2016",
             company="Fundação Municipal de Educação (FME) · Rio de Janeiro, Brazil",
             bullets=["Taught basic computer skills to young people and seniors, and an introduction to game programming with Scratch."]),
    ],
    skills=[
        ("Front-End", "Angular (RxJS, NgRx, Angular Material), TypeScript, JavaScript (ES6+), React, HTML5, CSS3, SASS/SCSS, Bootstrap, Responsive Design"),
        ("Architecture", "Micro-frontends, Component-based Architecture, Design Systems, Clean Code, SOLID"),
        ("Testing & Quality", "Unit Testing (Jasmine, Karma, Jest), E2E Testing (Appium), ESLint, Husky, Code Review, Accessibility (WCAG/ARIA), Web Performance (Lighthouse)"),
        ("DevOps & Tools", "Git (GitFlow), CI/CD Pipelines, Docker, Gulp, Google Analytics, REST APIs, SQL Server"),
        ("AI-Assisted Development", "GitHub Copilot, Devin"),
        ("Domain", "Banking, E-commerce"),
    ],
    edu=[
        ("Univesp", "Bachelor's degree, Information Technology", "Jul 2024 – Aug 2026"),
        ("Centro Universitário UniCarioca", "Bachelor's degree, Computer Science (not completed)", "2018 – 2020"),
        ("E.T.E. Visconde de Mauá (FAETEC)", "Technical Diploma, Electromechanics", "2010 – 2013"),
    ],
    langs=["Portuguese — native", "English — C1 (EF SET 65/100, 2025) · cert.efset.org/en/YLZUQ7"],
    certs=["EF SET English Certificate — C1 (65/100), Mar 2025", "SPA Development with Angular", "Code Versioning with Git and GitHub — DIO (2025)",
           "Microsoft SQL Server 2022: Advanced Queries", "Microsoft SQL Server 2022: Getting to Know SQL",
           "Getting Started with ASP.NET Core"],
)

(OUT / "cv-pt.html").write_text(render(PT), encoding="utf-8")
(OUT / "cv-en.html").write_text(render(EN), encoding="utf-8")
