# Broadcast Media Suite

A comprehensive desktop application suite for broadcast and media management operations. Built with Python and Tkinter, this suite provides professional tools for managing contracts, scheduling broadcasts, handling media assets, and coordinating social media presence.

## Features

### 📋 Contract Management (`contract.py`)
Complete contract lifecycle management system with:
- Multi-organization and department support
- Contract tracking with status workflows
- Financial management (amounts, currencies, VAT)
- Document attachment and versioning
- Approval workflows and history tracking
- Comprehensive reporting and analytics

### ✅ Document Approval System (`aprove.py`)
Enterprise document approval workflow featuring:
- Multi-stage approval routes
- Delegation and group approvals
- Deadline tracking and notifications
- Document type categorization
- Approval history and audit trails
- Status tracking and reporting

### 📺 Broadcast Schedule Manager (`schedule.py`)
TV channel programming and scheduling tool with:
- Daily broadcast grid management
- Program categorization and ratings
- Commercial block scheduling
- Sponsor and advertiser tracking
- Audience analytics integration
- Export capabilities (Excel, PDF)

### 🎬 Media Asset Manager (`mam.py`)
Digital asset management system providing:
- Media cataloging and metadata management
- Format and type classification
- Rights and licensing tracking
- Usage history and analytics
- Preview and thumbnail support
- Multi-territory rights management

### 🎥 Video Editor Interface (`editor.py`)
Simplified video editing workspace featuring:
- Media browser and asset library
- Timeline-based editing interface
- Clip properties and transformations
- Audio mixing controls
- Real-time preview
- Project management

### 📱 Social Media Manager (`smm.py`)
Multi-platform social media content management:
- Multi-network support (Instagram, Facebook, TikTok, VK, Telegram, WhatsApp)
- Content type management (Posts, Stories, Reels, Carousels)
- Publishing schedule and automation
- Engagement analytics and metrics
- Hashtag and audience targeting
- Media attachment handling

## Installation

### Prerequisites
- Python 3.10 or higher
- Tkinter (usually included with Python)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/stukenov/broadcast-media-suite.git
cd broadcast-media-suite
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. No additional dependencies required - uses Python standard library

## Usage

Each module can be run independently as a standalone application:

### Contract Management
```bash
python contract.py
```

### Document Approval
```bash
python aprove.py
```

### Broadcast Scheduling
```bash
python schedule.py
```

### Media Asset Management
```bash
python mam.py
```

### Video Editor
```bash
python editor.py
```

### Social Media Manager
```bash
python smm.py
```

## Application Screenshots

### Contract Management
- Advanced filtering by organization, contractor, type, and status
- Comprehensive contract details with multi-tab interface
- Document versioning and approval workflow integration

### Broadcast Scheduling
- Calendar-based program grid
- Real-time schedule visualization
- Commercial and sponsorship tracking
- Audience analytics integration

### Social Media Manager
- Unified dashboard for all social networks
- Post scheduling with preview
- Engagement metrics and analytics
- Multi-media attachment support

## Architecture

The suite is built using:
- **Python 3.10+**: Modern Python features and type hints
- **Tkinter**: Cross-platform GUI framework
- **ttk**: Themed widgets for modern appearance
- **Modular Design**: Each tool is independent and can be extended

## Use Cases

### Broadcasting Companies
- Schedule programming across multiple channels
- Manage content rights and licensing
- Track advertising and sponsorship agreements

### Media Production Houses
- Organize media assets and metadata
- Manage client contracts and deliverables
- Track project approvals and workflows

### Marketing Agencies
- Coordinate multi-platform social media campaigns
- Schedule content across client accounts
- Monitor engagement and performance metrics

### Corporate Media Departments
- Manage internal and external communications
- Track media asset usage and rights
- Handle contract and vendor management

## Development

### Project Structure
```
broadcast-media-suite/
├── contract.py         # Contract management
├── aprove.py          # Document approval
├── schedule.py        # Broadcast scheduling
├── mam.py             # Media asset manager
├── editor.py          # Video editor interface
├── smm.py             # Social media manager
├── pyproject.toml     # Project metadata
└── README.md          # Documentation
```

### Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### Future Enhancements

- [ ] Database backend integration (PostgreSQL/MySQL)
- [ ] REST API for external integrations
- [ ] Web-based interface option
- [ ] Real-time collaboration features
- [ ] Advanced analytics and reporting
- [ ] Cloud storage integration
- [ ] Mobile companion apps
- [ ] Multi-language support
- [ ] Plugin/extension system

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**Saken Tukenov**
- GitHub: [@stukenov](https://github.com/stukenov)

## Acknowledgments

Built with Python's powerful standard library and Tkinter framework, demonstrating that professional-grade applications can be created with minimal dependencies.

## Support

For issues, questions, or suggestions, please open an issue on the [GitHub repository](https://github.com/stukenov/broadcast-media-suite/issues).

---

**Note**: This suite provides UI frameworks and workflows. For production use, consider integrating with appropriate backend systems, databases, and API services based on your specific requirements.
