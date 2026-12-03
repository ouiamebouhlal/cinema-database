--
-- PostgreSQL database dump
--

\restrict B12l1H78DBQVhBAym0kBl8xFcsGyQajHraGEdlMnk3OHrJLWPuDn66XTGtRJQKS

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

-- Started on 2026-12-03 15:22:35

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 230 (class 1259 OID 34179)
-- Name: client; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.client (
    id_client integer NOT NULL,
    nom character varying(50) NOT NULL,
    prenom character varying(50) NOT NULL,
    email character varying(100) NOT NULL,
    mot_de_passe_hash text NOT NULL,
    telephone character varying(20),
    date_inscription timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.client OWNER TO postgres;

--
-- TOC entry 229 (class 1259 OID 34178)
-- Name: client_id_client_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.client_id_client_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.client_id_client_seq OWNER TO postgres;

--
-- TOC entry 5137 (class 0 OID 0)
-- Dependencies: 229
-- Name: client_id_client_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.client_id_client_seq OWNED BY public.client.id_client;


--
-- TOC entry 226 (class 1259 OID 34138)
-- Name: film; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.film (
    id_film integer NOT NULL,
    titre character varying(150) NOT NULL,
    duree integer NOT NULL,
    annee integer,
    realisateur character varying(100),
    synopsis text,
    age_min integer DEFAULT 0,
    id_genre integer,
    CONSTRAINT film_duree_check CHECK ((duree > 0))
);


ALTER TABLE public.film OWNER TO postgres;

--
-- TOC entry 225 (class 1259 OID 34137)
-- Name: film_id_film_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.film_id_film_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.film_id_film_seq OWNER TO postgres;

--
-- TOC entry 5138 (class 0 OID 0)
-- Dependencies: 225
-- Name: film_id_film_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.film_id_film_seq OWNED BY public.film.id_film;


--
-- TOC entry 220 (class 1259 OID 34098)
-- Name: genre; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.genre (
    id_genre integer NOT NULL,
    libelle character varying(50) NOT NULL
);


ALTER TABLE public.genre OWNER TO postgres;

--
-- TOC entry 219 (class 1259 OID 34097)
-- Name: genre_id_genre_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.genre_id_genre_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.genre_id_genre_seq OWNER TO postgres;

--
-- TOC entry 5139 (class 0 OID 0)
-- Dependencies: 219
-- Name: genre_id_genre_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.genre_id_genre_seq OWNED BY public.genre.id_genre;


--
-- TOC entry 236 (class 1259 OID 34242)
-- Name: paiement; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.paiement (
    id_paiement integer NOT NULL,
    id_ticket integer NOT NULL,
    montant numeric(8,2) NOT NULL,
    mode_paiement character varying(30),
    date_paiement timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    statut character varying(20) DEFAULT 'effectue'::character varying,
    CONSTRAINT paiement_montant_check CHECK ((montant >= (0)::numeric))
);


ALTER TABLE public.paiement OWNER TO postgres;

--
-- TOC entry 235 (class 1259 OID 34241)
-- Name: paiement_id_paiement_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.paiement_id_paiement_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.paiement_id_paiement_seq OWNER TO postgres;

--
-- TOC entry 5140 (class 0 OID 0)
-- Dependencies: 235
-- Name: paiement_id_paiement_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.paiement_id_paiement_seq OWNED BY public.paiement.id_paiement;


--
-- TOC entry 238 (class 1259 OID 34262)
-- Name: remboursement; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.remboursement (
    id_remboursement integer NOT NULL,
    id_ticket integer NOT NULL,
    montant numeric(8,2) NOT NULL,
    date_remboursement timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    motif text,
    CONSTRAINT remboursement_montant_check CHECK ((montant >= (0)::numeric))
);


ALTER TABLE public.remboursement OWNER TO postgres;

--
-- TOC entry 237 (class 1259 OID 34261)
-- Name: remboursement_id_remboursement_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.remboursement_id_remboursement_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.remboursement_id_remboursement_seq OWNER TO postgres;

--
-- TOC entry 5141 (class 0 OID 0)
-- Dependencies: 237
-- Name: remboursement_id_remboursement_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.remboursement_id_remboursement_seq OWNED BY public.remboursement.id_remboursement;


--
-- TOC entry 222 (class 1259 OID 34109)
-- Name: salle; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.salle (
    id_salle integer NOT NULL,
    nom character varying(50) NOT NULL,
    capacite integer NOT NULL,
    type character varying(30),
    CONSTRAINT salle_capacite_check CHECK ((capacite > 0))
);


ALTER TABLE public.salle OWNER TO postgres;

--
-- TOC entry 221 (class 1259 OID 34108)
-- Name: salle_id_salle_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.salle_id_salle_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.salle_id_salle_seq OWNER TO postgres;

--
-- TOC entry 5142 (class 0 OID 0)
-- Dependencies: 221
-- Name: salle_id_salle_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.salle_id_salle_seq OWNED BY public.salle.id_salle;


--
-- TOC entry 228 (class 1259 OID 34157)
-- Name: seance; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.seance (
    id_seance integer NOT NULL,
    id_film integer NOT NULL,
    id_salle integer NOT NULL,
    date_heure timestamp without time zone NOT NULL,
    langue character varying(30),
    statut character varying(20) DEFAULT 'programmee'::character varying
);


ALTER TABLE public.seance OWNER TO postgres;

--
-- TOC entry 227 (class 1259 OID 34156)
-- Name: seance_id_seance_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.seance_id_seance_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.seance_id_seance_seq OWNER TO postgres;

--
-- TOC entry 5143 (class 0 OID 0)
-- Dependencies: 227
-- Name: seance_id_seance_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.seance_id_seance_seq OWNED BY public.seance.id_seance;


--
-- TOC entry 224 (class 1259 OID 34120)
-- Name: siege; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.siege (
    id_siege integer NOT NULL,
    id_salle integer NOT NULL,
    rangee character varying(5) NOT NULL,
    numero integer NOT NULL,
    type character varying(30)
);


ALTER TABLE public.siege OWNER TO postgres;

--
-- TOC entry 223 (class 1259 OID 34119)
-- Name: siege_id_siege_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.siege_id_siege_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.siege_id_siege_seq OWNER TO postgres;

--
-- TOC entry 5144 (class 0 OID 0)
-- Dependencies: 223
-- Name: siege_id_siege_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.siege_id_siege_seq OWNED BY public.siege.id_siege;


--
-- TOC entry 232 (class 1259 OID 34196)
-- Name: tarif; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.tarif (
    id_tarif integer NOT NULL,
    libelle character varying(50) NOT NULL,
    prix numeric(8,2) NOT NULL,
    CONSTRAINT tarif_prix_check CHECK ((prix >= (0)::numeric))
);


ALTER TABLE public.tarif OWNER TO postgres;

--
-- TOC entry 231 (class 1259 OID 34195)
-- Name: tarif_id_tarif_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.tarif_id_tarif_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.tarif_id_tarif_seq OWNER TO postgres;

--
-- TOC entry 5145 (class 0 OID 0)
-- Dependencies: 231
-- Name: tarif_id_tarif_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.tarif_id_tarif_seq OWNED BY public.tarif.id_tarif;


--
-- TOC entry 234 (class 1259 OID 34207)
-- Name: ticket; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.ticket (
    id_ticket integer NOT NULL,
    id_seance integer NOT NULL,
    id_siege integer NOT NULL,
    id_client integer NOT NULL,
    id_tarif integer NOT NULL,
    statut character varying(20) DEFAULT 'en_attente'::character varying,
    date_reservation timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    date_expiration timestamp without time zone
);


ALTER TABLE public.ticket OWNER TO postgres;

--
-- TOC entry 233 (class 1259 OID 34206)
-- Name: ticket_id_ticket_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.ticket_id_ticket_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.ticket_id_ticket_seq OWNER TO postgres;

--
-- TOC entry 5146 (class 0 OID 0)
-- Dependencies: 233
-- Name: ticket_id_ticket_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.ticket_id_ticket_seq OWNED BY public.ticket.id_ticket;


--
-- TOC entry 4908 (class 2604 OID 34182)
-- Name: client id_client; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.client ALTER COLUMN id_client SET DEFAULT nextval('public.client_id_client_seq'::regclass);


--
-- TOC entry 4904 (class 2604 OID 34141)
-- Name: film id_film; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.film ALTER COLUMN id_film SET DEFAULT nextval('public.film_id_film_seq'::regclass);


--
-- TOC entry 4901 (class 2604 OID 34101)
-- Name: genre id_genre; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.genre ALTER COLUMN id_genre SET DEFAULT nextval('public.genre_id_genre_seq'::regclass);


--
-- TOC entry 4914 (class 2604 OID 34245)
-- Name: paiement id_paiement; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.paiement ALTER COLUMN id_paiement SET DEFAULT nextval('public.paiement_id_paiement_seq'::regclass);


--
-- TOC entry 4917 (class 2604 OID 34265)
-- Name: remboursement id_remboursement; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.remboursement ALTER COLUMN id_remboursement SET DEFAULT nextval('public.remboursement_id_remboursement_seq'::regclass);


--
-- TOC entry 4902 (class 2604 OID 34112)
-- Name: salle id_salle; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.salle ALTER COLUMN id_salle SET DEFAULT nextval('public.salle_id_salle_seq'::regclass);


--
-- TOC entry 4906 (class 2604 OID 34160)
-- Name: seance id_seance; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.seance ALTER COLUMN id_seance SET DEFAULT nextval('public.seance_id_seance_seq'::regclass);


--
-- TOC entry 4903 (class 2604 OID 34123)
-- Name: siege id_siege; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.siege ALTER COLUMN id_siege SET DEFAULT nextval('public.siege_id_siege_seq'::regclass);


--
-- TOC entry 4910 (class 2604 OID 34199)
-- Name: tarif id_tarif; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.tarif ALTER COLUMN id_tarif SET DEFAULT nextval('public.tarif_id_tarif_seq'::regclass);


--
-- TOC entry 4911 (class 2604 OID 34210)
-- Name: ticket id_ticket; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.ticket ALTER COLUMN id_ticket SET DEFAULT nextval('public.ticket_id_ticket_seq'::regclass);


--
-- TOC entry 5123 (class 0 OID 34179)
-- Dependencies: 230
-- Data for Name: client; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.client (id_client, nom, prenom, email, mot_de_passe_hash, telephone, date_inscription) FROM stdin;
1	Alaoui	Yasmine	yasmine@gmail.com	demo_hash_001	0612345678	2026-12-02 10:11:54.63798
2	Benali	Adam	adam@gmail.com	demo_hash_002	0623456789	2026-12-02 10:11:54.63798
3	El Amrani	Sara	sara@gmail.com	demo_hash_003	0634567890	2026-12-02 10:11:54.63798
4	Tazi	Mehdi	mehdi@gmail.com	demo_hash_004	0645678901	2026-12-02 10:11:54.63798
5	Bennani	Salma	salma@gmail.com	demo_hash_005	0656789012	2026-12-02 10:11:54.63798
6	Fassi	Omar	omar@gmail.com	demo_hash_006	0667890123	2026-12-02 10:11:54.63798
\.


--
-- TOC entry 5119 (class 0 OID 34138)
-- Dependencies: 226
-- Data for Name: film; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.film (id_film, titre, duree, annee, realisateur, synopsis, age_min, id_genre) FROM stdin;
1	Inception	148	2010	Christopher Nolan	A thief enters peoples dreams to steal secrets.	13	5
2	Titanic	195	1997	James Cameron	A love story aboard the famous Titanic ship.	13	6
3	Interstellar	169	2014	Christopher Nolan	A team travels through space to find a new home for humanity.	10	5
4	The Dark Knight	152	2008	Christopher Nolan	Batman fights the Joker to protect Gotham City.	13	1
5	Coco	105	2017	Lee Unkrich	A young boy discovers the world of his ancestors.	0	7
6	Joker	122	2019	Todd Phillips	The story of Arthur Fleck and his transformation.	17	3
7	Parasite	132	2019	Bong Joon-ho	A poor family becomes involved with a wealthy family.	17	8
8	Avatar	162	2009	James Cameron	A human explores the extraordinary world of Pandora.	13	5
\.


--
-- TOC entry 5113 (class 0 OID 34098)
-- Dependencies: 220
-- Data for Name: genre; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.genre (id_genre, libelle) FROM stdin;
1	Action
2	Comedie
3	Drame
4	Horreur
5	Science-fiction
6	Romance
7	Animation
8	Thriller
\.


--
-- TOC entry 5129 (class 0 OID 34242)
-- Dependencies: 236
-- Data for Name: paiement; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.paiement (id_paiement, id_ticket, montant, mode_paiement, date_paiement, statut) FROM stdin;
1	1	20.00	Carte bancaire	2026-12-02 09:02:00	effectue
2	2	15.00	Carte bancaire	2026-12-02 09:12:00	effectue
3	3	20.00	PayPal	2026-12-02 09:22:00	effectue
4	4	20.00	Carte bancaire	2026-12-02 09:32:00	effectue
5	5	12.00	Especes	2026-12-02 09:42:00	effectue
6	6	20.00	Carte bancaire	2026-12-02 09:47:00	rembourse
\.


--
-- TOC entry 5131 (class 0 OID 34262)
-- Dependencies: 238
-- Data for Name: remboursement; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.remboursement (id_remboursement, id_ticket, montant, date_remboursement, motif) FROM stdin;
1	6	20.00	2026-12-02 09:50:00	Annulation de la reservation par le client
\.


--
-- TOC entry 5115 (class 0 OID 34109)
-- Dependencies: 222
-- Data for Name: salle; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.salle (id_salle, nom, capacite, type) FROM stdin;
1	Salle 1 - IMAX	150	IMAX
2	Salle 2 - Gold	80	VIP
3	Salle 3 - Classic	100	Standard
4	Salle 4 - Family	60	Standard
\.


--
-- TOC entry 5121 (class 0 OID 34157)
-- Dependencies: 228
-- Data for Name: seance; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.seance (id_seance, id_film, id_salle, date_heure, langue, statut) FROM stdin;
1	1	1	2026-12-05 14:00:00	Francais	programmee
2	2	2	2026-12-05 17:00:00	Francais	programmee
3	3	1	2026-12-05 20:00:00	Anglais	programmee
4	4	3	2026-12-06 15:00:00	Francais	programmee
5	5	4	2026-12-06 11:00:00	Francais	programmee
6	6	2	2026-12-06 20:00:00	Anglais	programmee
7	7	3	2026-12-07 18:00:00	Francais	programmee
8	8	1	2026-12-07 21:00:00	Francais	programmee
\.


--
-- TOC entry 5117 (class 0 OID 34120)
-- Dependencies: 224
-- Data for Name: siege; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.siege (id_siege, id_salle, rangee, numero, type) FROM stdin;
1	1	A	1	Standard
2	1	A	2	Standard
3	1	A	3	Standard
4	1	A	4	Standard
5	1	A	5	Standard
6	1	A	6	Standard
7	1	A	7	Standard
8	1	A	8	Standard
9	1	A	9	Standard
10	1	A	10	Standard
11	1	A	11	Standard
12	1	A	12	Standard
13	1	A	13	Standard
14	1	A	14	Standard
15	1	A	15	Standard
16	1	B	1	Standard
17	1	B	2	Standard
18	1	B	3	Standard
19	1	B	4	Standard
20	1	B	5	Standard
21	1	B	6	Standard
22	1	B	7	Standard
23	1	B	8	Standard
24	1	B	9	Standard
25	1	B	10	Standard
26	1	B	11	Standard
27	1	B	12	Standard
28	1	B	13	Standard
29	1	B	14	Standard
30	1	B	15	Standard
31	1	C	1	Standard
32	1	C	2	Standard
33	1	C	3	Standard
34	1	C	4	Standard
35	1	C	5	Standard
36	1	C	6	Standard
37	1	C	7	Standard
38	1	C	8	Standard
39	1	C	9	Standard
40	1	C	10	Standard
41	1	C	11	Standard
42	1	C	12	Standard
43	1	C	13	Standard
44	1	C	14	Standard
45	1	C	15	Standard
46	1	D	1	Standard
47	1	D	2	Standard
48	1	D	3	Standard
49	1	D	4	Standard
50	1	D	5	Standard
51	1	D	6	Standard
52	1	D	7	Standard
53	1	D	8	Standard
54	1	D	9	Standard
55	1	D	10	Standard
56	1	D	11	Standard
57	1	D	12	Standard
58	1	D	13	Standard
59	1	D	14	Standard
60	1	D	15	Standard
61	1	E	1	Standard
62	1	E	2	Standard
63	1	E	3	Standard
64	1	E	4	Standard
65	1	E	5	Standard
66	1	E	6	Standard
67	1	E	7	Standard
68	1	E	8	Standard
69	1	E	9	Standard
70	1	E	10	Standard
71	1	E	11	Standard
72	1	E	12	Standard
73	1	E	13	Standard
74	1	E	14	Standard
75	1	E	15	Standard
76	1	F	1	Standard
77	1	F	2	Standard
78	1	F	3	Standard
79	1	F	4	Standard
80	1	F	5	Standard
81	1	F	6	Standard
82	1	F	7	Standard
83	1	F	8	Standard
84	1	F	9	Standard
85	1	F	10	Standard
86	1	F	11	Standard
87	1	F	12	Standard
88	1	F	13	Standard
89	1	F	14	Standard
90	1	F	15	Standard
91	1	G	1	Standard
92	1	G	2	Standard
93	1	G	3	Standard
94	1	G	4	Standard
95	1	G	5	Standard
96	1	G	6	Standard
97	1	G	7	Standard
98	1	G	8	Standard
99	1	G	9	Standard
100	1	G	10	Standard
101	1	G	11	Standard
102	1	G	12	Standard
103	1	G	13	Standard
104	1	G	14	Standard
105	1	G	15	Standard
106	1	H	1	Standard
107	1	H	2	Standard
108	1	H	3	Standard
109	1	H	4	Standard
110	1	H	5	Standard
111	1	H	6	Standard
112	1	H	7	Standard
113	1	H	8	Standard
114	1	H	9	Standard
115	1	H	10	Standard
116	1	H	11	Standard
117	1	H	12	Standard
118	1	H	13	Standard
119	1	H	14	Standard
120	1	H	15	Standard
121	1	I	1	Standard
122	1	I	2	Standard
123	1	I	3	Standard
124	1	I	4	Standard
125	1	I	5	Standard
126	1	I	6	Standard
127	1	I	7	Standard
128	1	I	8	Standard
129	1	I	9	Standard
130	1	I	10	Standard
131	1	I	11	Standard
132	1	I	12	Standard
133	1	I	13	Standard
134	1	I	14	Standard
135	1	I	15	Standard
136	1	J	1	Standard
137	1	J	2	Standard
138	1	J	3	Standard
139	1	J	4	Standard
140	1	J	5	Standard
141	1	J	6	Standard
142	1	J	7	Standard
143	1	J	8	Standard
144	1	J	9	Standard
145	1	J	10	Standard
146	1	J	11	Standard
147	1	J	12	Standard
148	1	J	13	Standard
149	1	J	14	Standard
150	1	J	15	Standard
151	2	A	1	VIP
152	2	A	2	VIP
153	2	A	3	VIP
154	2	A	4	VIP
155	2	A	5	VIP
156	2	A	6	VIP
157	2	A	7	VIP
158	2	A	8	VIP
159	2	A	9	VIP
160	2	A	10	VIP
161	2	B	1	VIP
162	2	B	2	VIP
163	2	B	3	VIP
164	2	B	4	VIP
165	2	B	5	VIP
166	2	B	6	VIP
167	2	B	7	VIP
168	2	B	8	VIP
169	2	B	9	VIP
170	2	B	10	VIP
171	2	C	1	VIP
172	2	C	2	VIP
173	2	C	3	VIP
174	2	C	4	VIP
175	2	C	5	VIP
176	2	C	6	VIP
177	2	C	7	VIP
178	2	C	8	VIP
179	2	C	9	VIP
180	2	C	10	VIP
181	2	D	1	VIP
182	2	D	2	VIP
183	2	D	3	VIP
184	2	D	4	VIP
185	2	D	5	VIP
186	2	D	6	VIP
187	2	D	7	VIP
188	2	D	8	VIP
189	2	D	9	VIP
190	2	D	10	VIP
191	2	E	1	VIP
192	2	E	2	VIP
193	2	E	3	VIP
194	2	E	4	VIP
195	2	E	5	VIP
196	2	E	6	VIP
197	2	E	7	VIP
198	2	E	8	VIP
199	2	E	9	VIP
200	2	E	10	VIP
201	2	F	1	VIP
202	2	F	2	VIP
203	2	F	3	VIP
204	2	F	4	VIP
205	2	F	5	VIP
206	2	F	6	VIP
207	2	F	7	VIP
208	2	F	8	VIP
209	2	F	9	VIP
210	2	F	10	VIP
211	2	G	1	VIP
212	2	G	2	VIP
213	2	G	3	VIP
214	2	G	4	VIP
215	2	G	5	VIP
216	2	G	6	VIP
217	2	G	7	VIP
218	2	G	8	VIP
219	2	G	9	VIP
220	2	G	10	VIP
221	2	H	1	VIP
222	2	H	2	VIP
223	2	H	3	VIP
224	2	H	4	VIP
225	2	H	5	VIP
226	2	H	6	VIP
227	2	H	7	VIP
228	2	H	8	VIP
229	2	H	9	VIP
230	2	H	10	VIP
231	3	A	1	Standard
232	3	A	2	Standard
233	3	A	3	Standard
234	3	A	4	Standard
235	3	A	5	Standard
236	3	A	6	Standard
237	3	A	7	Standard
238	3	A	8	Standard
239	3	A	9	Standard
240	3	A	10	Standard
241	3	B	1	Standard
242	3	B	2	Standard
243	3	B	3	Standard
244	3	B	4	Standard
245	3	B	5	Standard
246	3	B	6	Standard
247	3	B	7	Standard
248	3	B	8	Standard
249	3	B	9	Standard
250	3	B	10	Standard
251	3	C	1	Standard
252	3	C	2	Standard
253	3	C	3	Standard
254	3	C	4	Standard
255	3	C	5	Standard
256	3	C	6	Standard
257	3	C	7	Standard
258	3	C	8	Standard
259	3	C	9	Standard
260	3	C	10	Standard
261	3	D	1	Standard
262	3	D	2	Standard
263	3	D	3	Standard
264	3	D	4	Standard
265	3	D	5	Standard
266	3	D	6	Standard
267	3	D	7	Standard
268	3	D	8	Standard
269	3	D	9	Standard
270	3	D	10	Standard
271	3	E	1	Standard
272	3	E	2	Standard
273	3	E	3	Standard
274	3	E	4	Standard
275	3	E	5	Standard
276	3	E	6	Standard
277	3	E	7	Standard
278	3	E	8	Standard
279	3	E	9	Standard
280	3	E	10	Standard
281	3	F	1	Standard
282	3	F	2	Standard
283	3	F	3	Standard
284	3	F	4	Standard
285	3	F	5	Standard
286	3	F	6	Standard
287	3	F	7	Standard
288	3	F	8	Standard
289	3	F	9	Standard
290	3	F	10	Standard
291	3	G	1	Standard
292	3	G	2	Standard
293	3	G	3	Standard
294	3	G	4	Standard
295	3	G	5	Standard
296	3	G	6	Standard
297	3	G	7	Standard
298	3	G	8	Standard
299	3	G	9	Standard
300	3	G	10	Standard
301	3	H	1	Standard
302	3	H	2	Standard
303	3	H	3	Standard
304	3	H	4	Standard
305	3	H	5	Standard
306	3	H	6	Standard
307	3	H	7	Standard
308	3	H	8	Standard
309	3	H	9	Standard
310	3	H	10	Standard
311	3	I	1	Standard
312	3	I	2	Standard
313	3	I	3	Standard
314	3	I	4	Standard
315	3	I	5	Standard
316	3	I	6	Standard
317	3	I	7	Standard
318	3	I	8	Standard
319	3	I	9	Standard
320	3	I	10	Standard
321	3	J	1	Standard
322	3	J	2	Standard
323	3	J	3	Standard
324	3	J	4	Standard
325	3	J	5	Standard
326	3	J	6	Standard
327	3	J	7	Standard
328	3	J	8	Standard
329	3	J	9	Standard
330	3	J	10	Standard
331	4	A	1	Standard
332	4	A	2	Standard
333	4	A	3	Standard
334	4	A	4	Standard
335	4	A	5	Standard
336	4	A	6	Standard
337	4	A	7	Standard
338	4	A	8	Standard
339	4	A	9	Standard
340	4	A	10	Standard
341	4	B	1	Standard
342	4	B	2	Standard
343	4	B	3	Standard
344	4	B	4	Standard
345	4	B	5	Standard
346	4	B	6	Standard
347	4	B	7	Standard
348	4	B	8	Standard
349	4	B	9	Standard
350	4	B	10	Standard
351	4	C	1	Standard
352	4	C	2	Standard
353	4	C	3	Standard
354	4	C	4	Standard
355	4	C	5	Standard
356	4	C	6	Standard
357	4	C	7	Standard
358	4	C	8	Standard
359	4	C	9	Standard
360	4	C	10	Standard
361	4	D	1	Standard
362	4	D	2	Standard
363	4	D	3	Standard
364	4	D	4	Standard
365	4	D	5	Standard
366	4	D	6	Standard
367	4	D	7	Standard
368	4	D	8	Standard
369	4	D	9	Standard
370	4	D	10	Standard
371	4	E	1	Standard
372	4	E	2	Standard
373	4	E	3	Standard
374	4	E	4	Standard
375	4	E	5	Standard
376	4	E	6	Standard
377	4	E	7	Standard
378	4	E	8	Standard
379	4	E	9	Standard
380	4	E	10	Standard
381	4	F	1	Standard
382	4	F	2	Standard
383	4	F	3	Standard
384	4	F	4	Standard
385	4	F	5	Standard
386	4	F	6	Standard
387	4	F	7	Standard
388	4	F	8	Standard
389	4	F	9	Standard
390	4	F	10	Standard
\.


--
-- TOC entry 5125 (class 0 OID 34196)
-- Dependencies: 232
-- Data for Name: tarif; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tarif (id_tarif, libelle, prix) FROM stdin;
1	Tarif normal	20.00
2	Tarif etudiant	15.00
3	Tarif enfant	12.00
\.


--
-- TOC entry 5127 (class 0 OID 34207)
-- Dependencies: 234
-- Data for Name: ticket; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.ticket (id_ticket, id_seance, id_siege, id_client, id_tarif, statut, date_reservation, date_expiration) FROM stdin;
1	1	1	1	1	valide	2026-12-02 09:00:00	\N
2	2	152	2	2	valide	2026-12-02 09:10:00	\N
3	3	3	3	1	valide	2026-12-02 09:20:00	\N
4	4	231	4	1	valide	2026-12-02 09:30:00	\N
5	5	331	5	3	valide	2026-12-02 09:40:00	\N
6	6	153	6	1	rembourse	2026-12-02 09:45:00	\N
7	7	232	1	2	en_attente	2026-12-02 10:11:54.63798	2026-12-02 10:21:54.63798
\.


--
-- TOC entry 5147 (class 0 OID 0)
-- Dependencies: 229
-- Name: client_id_client_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.client_id_client_seq', 6, true);


--
-- TOC entry 5148 (class 0 OID 0)
-- Dependencies: 225
-- Name: film_id_film_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.film_id_film_seq', 8, true);


--
-- TOC entry 5149 (class 0 OID 0)
-- Dependencies: 219
-- Name: genre_id_genre_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.genre_id_genre_seq', 8, true);


--
-- TOC entry 5150 (class 0 OID 0)
-- Dependencies: 235
-- Name: paiement_id_paiement_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.paiement_id_paiement_seq', 6, true);


--
-- TOC entry 5151 (class 0 OID 0)
-- Dependencies: 237
-- Name: remboursement_id_remboursement_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.remboursement_id_remboursement_seq', 1, true);


--
-- TOC entry 5152 (class 0 OID 0)
-- Dependencies: 221
-- Name: salle_id_salle_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.salle_id_salle_seq', 4, true);


--
-- TOC entry 5153 (class 0 OID 0)
-- Dependencies: 227
-- Name: seance_id_seance_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.seance_id_seance_seq', 8, true);


--
-- TOC entry 5154 (class 0 OID 0)
-- Dependencies: 223
-- Name: siege_id_siege_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.siege_id_siege_seq', 390, true);


--
-- TOC entry 5155 (class 0 OID 0)
-- Dependencies: 231
-- Name: tarif_id_tarif_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tarif_id_tarif_seq', 3, true);


--
-- TOC entry 5156 (class 0 OID 0)
-- Dependencies: 233
-- Name: ticket_id_ticket_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.ticket_id_ticket_seq', 7, true);


--
-- TOC entry 4939 (class 2606 OID 34194)
-- Name: client client_email_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.client
    ADD CONSTRAINT client_email_key UNIQUE (email);


--
-- TOC entry 4941 (class 2606 OID 34192)
-- Name: client client_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.client
    ADD CONSTRAINT client_pkey PRIMARY KEY (id_client);


--
-- TOC entry 4935 (class 2606 OID 34150)
-- Name: film film_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.film
    ADD CONSTRAINT film_pkey PRIMARY KEY (id_film);


--
-- TOC entry 4925 (class 2606 OID 34107)
-- Name: genre genre_libelle_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.genre
    ADD CONSTRAINT genre_libelle_key UNIQUE (libelle);


--
-- TOC entry 4927 (class 2606 OID 34105)
-- Name: genre genre_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.genre
    ADD CONSTRAINT genre_pkey PRIMARY KEY (id_genre);


--
-- TOC entry 4948 (class 2606 OID 34255)
-- Name: paiement paiement_id_ticket_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.paiement
    ADD CONSTRAINT paiement_id_ticket_key UNIQUE (id_ticket);


--
-- TOC entry 4950 (class 2606 OID 34253)
-- Name: paiement paiement_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.paiement
    ADD CONSTRAINT paiement_pkey PRIMARY KEY (id_paiement);


--
-- TOC entry 4952 (class 2606 OID 34276)
-- Name: remboursement remboursement_id_ticket_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.remboursement
    ADD CONSTRAINT remboursement_id_ticket_key UNIQUE (id_ticket);


--
-- TOC entry 4954 (class 2606 OID 34274)
-- Name: remboursement remboursement_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.remboursement
    ADD CONSTRAINT remboursement_pkey PRIMARY KEY (id_remboursement);


--
-- TOC entry 4929 (class 2606 OID 34118)
-- Name: salle salle_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.salle
    ADD CONSTRAINT salle_pkey PRIMARY KEY (id_salle);


--
-- TOC entry 4937 (class 2606 OID 34167)
-- Name: seance seance_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.seance
    ADD CONSTRAINT seance_pkey PRIMARY KEY (id_seance);


--
-- TOC entry 4931 (class 2606 OID 34131)
-- Name: siege siege_id_salle_rangee_numero_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.siege
    ADD CONSTRAINT siege_id_salle_rangee_numero_key UNIQUE (id_salle, rangee, numero);


--
-- TOC entry 4933 (class 2606 OID 34129)
-- Name: siege siege_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.siege
    ADD CONSTRAINT siege_pkey PRIMARY KEY (id_siege);


--
-- TOC entry 4943 (class 2606 OID 34205)
-- Name: tarif tarif_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.tarif
    ADD CONSTRAINT tarif_pkey PRIMARY KEY (id_tarif);


--
-- TOC entry 4945 (class 2606 OID 34219)
-- Name: ticket ticket_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.ticket
    ADD CONSTRAINT ticket_pkey PRIMARY KEY (id_ticket);


--
-- TOC entry 4946 (class 1259 OID 34240)
-- Name: unique_ticket_actif; Type: INDEX; Schema: public; Owner: postgres
--

CREATE UNIQUE INDEX unique_ticket_actif ON public.ticket USING btree (id_seance, id_siege) WHERE ((statut)::text = ANY ((ARRAY['en_attente'::character varying, 'valide'::character varying])::text[]));


--
-- TOC entry 4956 (class 2606 OID 34151)
-- Name: film film_id_genre_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.film
    ADD CONSTRAINT film_id_genre_fkey FOREIGN KEY (id_genre) REFERENCES public.genre(id_genre);


--
-- TOC entry 4963 (class 2606 OID 34256)
-- Name: paiement paiement_id_ticket_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.paiement
    ADD CONSTRAINT paiement_id_ticket_fkey FOREIGN KEY (id_ticket) REFERENCES public.ticket(id_ticket);


--
-- TOC entry 4964 (class 2606 OID 34277)
-- Name: remboursement remboursement_id_ticket_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.remboursement
    ADD CONSTRAINT remboursement_id_ticket_fkey FOREIGN KEY (id_ticket) REFERENCES public.ticket(id_ticket);


--
-- TOC entry 4957 (class 2606 OID 34168)
-- Name: seance seance_id_film_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.seance
    ADD CONSTRAINT seance_id_film_fkey FOREIGN KEY (id_film) REFERENCES public.film(id_film);


--
-- TOC entry 4958 (class 2606 OID 34173)
-- Name: seance seance_id_salle_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.seance
    ADD CONSTRAINT seance_id_salle_fkey FOREIGN KEY (id_salle) REFERENCES public.salle(id_salle);


--
-- TOC entry 4955 (class 2606 OID 34132)
-- Name: siege siege_id_salle_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.siege
    ADD CONSTRAINT siege_id_salle_fkey FOREIGN KEY (id_salle) REFERENCES public.salle(id_salle);


--
-- TOC entry 4959 (class 2606 OID 34230)
-- Name: ticket ticket_id_client_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.ticket
    ADD CONSTRAINT ticket_id_client_fkey FOREIGN KEY (id_client) REFERENCES public.client(id_client);


--
-- TOC entry 4960 (class 2606 OID 34220)
-- Name: ticket ticket_id_seance_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.ticket
    ADD CONSTRAINT ticket_id_seance_fkey FOREIGN KEY (id_seance) REFERENCES public.seance(id_seance);


--
-- TOC entry 4961 (class 2606 OID 34225)
-- Name: ticket ticket_id_siege_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.ticket
    ADD CONSTRAINT ticket_id_siege_fkey FOREIGN KEY (id_siege) REFERENCES public.siege(id_siege);


--
-- TOC entry 4962 (class 2606 OID 34235)
-- Name: ticket ticket_id_tarif_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.ticket
    ADD CONSTRAINT ticket_id_tarif_fkey FOREIGN KEY (id_tarif) REFERENCES public.tarif(id_tarif);


-- Completed on 2026-12-03 15:22:35

--
-- PostgreSQL database dump complete
--

\unrestrict B12l1H78DBQVhBAym0kBl8xFcsGyQajHraGEdlMnk3OHrJLWPuDn66XTGtRJQKS

