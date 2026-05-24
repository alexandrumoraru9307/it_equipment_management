import { registry } from "@web/core/registry";
import { Component } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";
import { Dialog } from "@web/core/dialog/dialog";

export class HelloHoverWidget extends Component {
    static template = "it_equipment_management.HelloHoverWidget";

    setup() {
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.dialog = useService("dialog");
        
        this.lastStatusChange = null;
        this.isLoadingHover = false;

        this.statusConfig = {
            stock: { icon: "fa-cube", color: "#2ecc71", label: "Stock" },
            assigned: { icon: "fa-user", color: "#3498db", label: "Assigned" },
            discarded: { icon: "fa-trash", color: "#e74c3c", label: "Discarded" },
        };
    }

    async onHover(ev) {
        if (this.isLoadingHover) return;
        
        const equipmentId = this.props.record?.resId;
        if (!equipmentId) {
            ev.target.title = "No equipment data";
            return;
        }

        if (!this.lastStatusChange) {
            this.isLoadingHover = true;
            try {
                const statusChanges = await this.orm.call(
                    "equipment.equipment",
                    "get_status_history",
                    [equipmentId]
                );
                
                if (statusChanges && statusChanges.length > 0) {
                    this.lastStatusChange = statusChanges[0];
                    const statusLabel = this.statusConfig[this.lastStatusChange.new_status]?.label || this.lastStatusChange.new_status;
                    ev.target.title = `Last change: ${statusLabel}\nChanged on: ${this.lastStatusChange.created_at}${this.lastStatusChange.changed_by ? '\nBy: ' + this.lastStatusChange.changed_by : ''}`;
                } else {
                    ev.target.title = "No status changes recorded";
                }
            } catch (err) {
                console.error("Failed to load status change:", err);
                ev.target.title = "Status history unavailable";
            } finally {
                this.isLoadingHover = false;
            }
        } else {
            const statusLabel = this.statusConfig[this.lastStatusChange.new_status]?.label || this.lastStatusChange.new_status;
            ev.target.title = `Last change: ${statusLabel}\nChanged on: ${this.lastStatusChange.created_at}${this.lastStatusChange.changed_by ? '\nBy: ' + this.lastStatusChange.changed_by : ''}`;
        }
    }

    get currentStatusConfig() {
        return this.statusConfig[this.statusValue] || this.statusConfig.stock;
    }

    get statusValue() {
        return this.props.record.data.status || "stock";
    }

    async openStatusHistory(ev) {
        ev?.stopPropagation?.();

        const equipmentId = this.props.record?.resId;

        if (!equipmentId) {
            this.notification.add("Missing equipment ID", { type: "warning" });
            return;
        }

        try {
            const statusChanges = await this.orm.call(
                "equipment.equipment",
                "get_status_history",
                [equipmentId]
            );

            this.dialog.add(StatusHistoryDialog, {
                title: "Equipment Status History: " + this.props.record?.data?.name || "Equipment",
                statusChanges,
                equipmentName: this.props.record?.data?.name || "Equipment",
                currentStatus: this.statusValue,
            });

        } catch (err) {
            console.error(err);
            this.notification.add("Failed to load status history", { type: "danger" });
        }
    }
}

registry.category("fields").add("hello_hover", {
    component: HelloHoverWidget,
});


export class StatusHistoryDialog extends Component {
    static components = { Dialog }; 
    static template = "it_equipment_management.StatusHistoryDialog";

    setup() {
        this.statusLabels = {
            stock: "Stock",
            assigned: "Assigned",
            discarded: "Discarded",
        };
    }

    getStatusIcon(status) {
        const icons = {
            stock: "fa-cube",
            assigned: "fa-user",
            discarded: "fa-trash",
        };
        return icons[status] || "fa-question";
    }
}