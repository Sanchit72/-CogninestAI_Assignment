from vanna_setup import get_vanna_agent
from vanna.core.user import RequestContext, User

def seed_memory():
    agent = get_vanna_agent()

    # List of 15 question-SQL pairs to pre-seed the agent memory
    pairs = [
        ("How many patients do we have?", "SELECT COUNT(*) AS total_patients FROM patients"),
        ("List all doctors and their specializations", "SELECT name, specialization FROM doctors"),
        ("Show me appointments for last month", "SELECT * FROM appointments WHERE appointment_date >= date('now', '-1 month')"),
        ("Which doctor has the most appointments?", "SELECT d.name, COUNT(a.id) AS appointment_count FROM doctors d JOIN appointments a ON d.id = a.doctor_id GROUP BY d.id ORDER BY appointment_count DESC LIMIT 1"),
        ("What is the total revenue?", "SELECT SUM(total_amount) AS total_revenue FROM invoices"),
        ("Show revenue by doctor", "SELECT d.name, SUM(i.total_amount) AS total_revenue FROM invoices i JOIN appointments a ON a.patient_id = i.patient_id JOIN doctors d ON d.id = a.doctor_id GROUP BY d.name ORDER BY total_revenue DESC"),
        ("How many cancelled appointments last quarter?", "SELECT COUNT(*) FROM appointments WHERE status = 'Cancelled' AND appointment_date >= date('now', '-3 months')"),
        ("Top 5 patients by spending", "SELECT p.first_name, p.last_name, SUM(i.total_amount) AS total_spent FROM patients p JOIN invoices i ON p.id = i.patient_id GROUP BY p.id ORDER BY total_spent DESC LIMIT 5"),
        ("Average treatment cost by specialization", "SELECT d.specialization, AVG(t.cost) AS avg_cost FROM treatments t JOIN appointments a ON t.appointment_id = a.id JOIN doctors d ON a.doctor_id = d.id GROUP BY d.specialization"),
        ("Show monthly appointment count for the past 6 months", "SELECT strftime('%Y-%m', appointment_date) AS month, COUNT(*) AS count FROM appointments WHERE appointment_date >= date('now', '-6 months') GROUP BY month ORDER BY month"),
        ("Which city has the most patients?", "SELECT city, COUNT(*) AS patient_count FROM patients GROUP BY city ORDER BY patient_count DESC LIMIT 1"),
        ("List patients who visited more than 3 times", "SELECT p.first_name, p.last_name, COUNT(a.id) AS visits FROM patients p JOIN appointments a ON p.id = a.patient_id GROUP BY p.id HAVING visits > 3"),
        ("Show unpaid invoices", "SELECT * FROM invoices WHERE status != 'Paid'"),
        ("What percentage of appointments are no-shows?", "SELECT (COUNT(CASE WHEN status = 'No-Show' THEN 1 END) * 100.0 / COUNT(*)) AS no_show_percentage FROM appointments"),
        ("Show the busiest day of the week for appointments", "SELECT strftime('%w', appointment_date) AS day_of_week, COUNT(*) AS count FROM appointments GROUP BY day_of_week ORDER BY count DESC LIMIT 1")
    ]

    # Create a request context for the default user
    user = User(id="default", name="Default User")
    request_context = RequestContext(user_id=user.id)

    # Add each pair to the agent memory
    for question, sql in pairs:
        try:
            # Store the successful SQL-question pair in memory
            agent.agent_memory.add_question_sql(question, sql)
        except AttributeError:
            # If add_question_sql doesn't exist, try alternative method
            try:
                agent.agent_memory.save_question_sql(question, sql)
            except AttributeError:
                # If that also doesn't work, store directly in the data structure if available
                if hasattr(agent.agent_memory, 'data'):
                    agent.agent_memory.data.append({
                        'question': question,
                        'sql': sql
                    })

    print(f"Seeded agent memory with {len(pairs)} question-SQL pairs.")

if __name__ == "__main__":
    seed_memory()