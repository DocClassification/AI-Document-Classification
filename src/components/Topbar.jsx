import { Search, Bell, UserRound } from "lucide-react";
import "./Topbar.css";

function Topbar() {
  return (
    <header className="topbar">
      <div className="topbar-search">
        <Search size={20} />

        <input
          type="text"
          placeholder="Search documents..."
          aria-label="Search documents"
        />
      </div>

      <div className="topbar-actions">
        <button
          className="topbar-icon-button"
          aria-label="Notifications"
          title="Notifications"
        >
          <Bell size={20} />
        </button>

        <button className="topbar-profile">
          <UserRound size={20} />
          <span>Login</span>
        </button>
      </div>
    </header>
  );
}

export default Topbar;
