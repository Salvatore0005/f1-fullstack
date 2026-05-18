import mysql.connector

def setup_database():
    try:
        mydb=mysql.connector.connect(
            host="localhost",
            user="root",
            password=""
        )
        mycursor=mydb.cursor()

        print("Connessione a MaraiaDB stabilita!")
        
        mycursor.execute("CREATE DATABASE IF NOT EXISTS formula1")
        mycursor.execute("USE formula1")
        print("Database formula1 pronto")

        mycursor.execute("""
        CREATE TABLE IF NOT EXISTS circuiti (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nome VARCHAR(100) NOT NULL,
                localita VARCHAR(100),
                nazione VARCHAR(50),
                lunghezza_km DECIMAL(5,3),
                numero_curve INT,
                record_sul_giro VARCHAR(20),
                capacita_spettatori INT,
                tipo_circuito ENUM('Cittadino', 'Permanente', 'Ibrido')
            )""")

        mycursor.execute("""
            CREATE TABLE IF NOT EXISTS sponsor (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nome_societa VARCHAR(100) NOT NULL,
                settore_merceologico VARCHAR(100),
                valore_contratto_annuo DECIMAL(15,2),
                scadenza_contratto DATE
            )""")

        mycursor.execute("""
            CREATE TABLE IF NOT EXISTS scuderie (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nome VARCHAR(100) NOT NULL,
                sede_legale VARCHAR(100),
                team_principal VARCHAR(100),
                costruttore_motore VARCHAR(50),
                anno_fondazione INT,
                titoli_costruttori_vinti INT DEFAULT 0,
                id_sponsor INT,
                FOREIGN KEY (id_sponsor) REFERENCES sponsor(id) ON DELETE SET NULL
            )""")

        mycursor.execute("""
        CREATE TABLE IF NOT EXISTS macchine (
                id INT AUTO_INCREMENT PRIMARY KEY,
                modello_sigla VARCHAR(50) NOT NULL,
                power_unit_modello VARCHAR(100),
                peso_kg DECIMAL(5,2),
                id_scuderia INT,
                FOREIGN KEY (id_scuderia) REFERENCES scuderie(id) ON DELETE CASCADE
            )""")

        mycursor.execute("""
            CREATE TABLE IF NOT EXISTS piloti (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nome VARCHAR(50) NOT NULL,
                cognome VARCHAR(50) NOT NULL,
                data_nascita DATE,
                nazionalita VARCHAR(50),
                numero_gara INT UNIQUE,
                stipendio_annuo DECIMAL(15,2),
                id_scuderia INT,
                FOREIGN KEY (id_scuderia) REFERENCES scuderie(id) ON DELETE SET NULL
            )""")

        mycursor.execute("""
            CREATE TABLE IF NOT EXISTS gran_premi (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nome_evento VARCHAR(100),
                edizione_numero INT,
                data_inizio DATE,
                meteo_previsto VARCHAR(100),
                id_circuito INT,
                FOREIGN KEY (id_circuito) REFERENCES circuiti(id) ON DELETE CASCADE
            )""")

        mycursor.execute("""
            CREATE TABLE IF NOT EXISTS sessioni (
                id INT AUTO_INCREMENT PRIMARY KEY,
                tipo ENUM('FP1', 'FP2', 'FP3', 'Qualifiche', 'Sprint', 'Gara'),
                orario_inizio DATETIME,
                id_gran_premio INT,
                FOREIGN KEY (id_gran_premio) REFERENCES gran_premi(id) ON DELETE CASCADE
            )""")

        mycursor.execute("""
            CREATE TABLE IF NOT EXISTS risultati (
                id INT AUTO_INCREMENT PRIMARY KEY,
                posizione_finale INT,
                punti_assegnati DECIMAL(4,1),
                giro_veloce BOOLEAN DEFAULT FALSE,
                numero_pit_stop INT,
                id_pilota INT,
                id_sessione INT,
                FOREIGN KEY (id_pilota) REFERENCES piloti(id) ON DELETE CASCADE,
                FOREIGN KEY (id_sessione) REFERENCES sessioni(id) ON DELETE CASCADE
            )""")

        mycursor.execute("""
            CREATE TABLE IF NOT EXISTS squalifiche (
                id INT AUTO_INCREMENT PRIMARY KEY,
                tipo_infrazione VARCHAR(255),
                penalita_secondi INT,
                id_risultato INT,
                FOREIGN KEY (id_risultato) REFERENCES risultati(id) ON DELETE CASCADE
            )""")

        mycursor.execute("DELETE FROM piloti")
        mycursor.execute("DELETE FROM scuderie")
        mycursor.execute("DELETE FROM sponsor")

        mycursor.execute("INSERT INTO sponsor (nome_societa, settore_merceologico) VALUES ('Pirelli', 'Pneumatici')")

        mycursor.execute("INSERT INTO scuderie (nome, team_principal, costruttore_motore, anno_fondazione, id_sponsor) VALUES ('Ferrari', 'Fred Vasseur', 'Ferrari', 1929, 1)")
        mycursor.execute("INSERT INTO scuderie (nome, team_principal, costruttore_motore, anno_fondazione, id_sponsor) VALUES ('Red Bull Racing', 'Christian Horner', 'Honda RBPT', 2005, 1)")

        mycursor.execute("INSERT INTO piloti (nome, cognome, numero_gara, id_scuderia) VALUES ('Charles', 'Leclerc', 16, 1)")
        mycursor.execute("INSERT INTO piloti (nome, cognome, numero_gara, id_scuderia) VALUES ('Carlos', 'Sainz', 55, 1)")
        mycursor.execute("INSERT INTO piloti (nome, cognome, numero_gara, id_scuderia) VALUES ('Max', 'Verstappen', 1, 2)")

        mydb.commit()
    except mysql.connector.Error as err:
        print(f"Errore di MariaDB: {err}")

if __name__== '__main__':
    setup_database()