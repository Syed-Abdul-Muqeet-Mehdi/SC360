const modules = [
  ["User Authentication and Account Management", "Implemented"],
  ["Academic Management System", "Implemented (core entities)"],
  ["Learning and Content Management", "Planned extension"],
  ["Communication and Interaction Module", "Implemented (announcements/messages)"],
  ["Administrative and Institutional Management", "Implemented (RBAC + user management)"],
  ["Financial Management", "Implemented (fees/scholarships)"],
  ["Reporting and Monitoring", "Implemented (dashboard endpoint)"],
  ["Notification and Real-Time Services", "Planned (Firestore integration point)"]
];

const optionalUnits = ["Online Classes", "Online Meetings", "Online Tests / Papers"];
const exclusions = [
  "Native Android/iOS apps",
  "Online banking integration",
  "Offline mode with local sync"
];

export function ModulesPage() {
  return (
    <section>
      <h2>High-Level System Components</h2>
      <div className="card">
        <table>
          <thead>
            <tr>
              <th>Module</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {modules.map(([module, status]) => (
              <tr key={module}>
                <td>{module}</td>
                <td>{status}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="grid-two">
        <article className="card">
          <h3>Optional Functional Units</h3>
          <ul>
            {optionalUnits.map((unit) => (
              <li key={unit}>{unit}</li>
            ))}
          </ul>
        </article>

        <article className="card">
          <h3>Scope Exclusions</h3>
          <ul>
            {exclusions.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        </article>
      </div>
    </section>
  );
}
