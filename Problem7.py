import csv
import json
from functools import reduce

class GreenCitySystem:
    def __init__(self):
        self.collection_records = []
        self.recycling_records = []
        self.valid_materials = {'Plastic', 'Paper', 'Metal', 'Glass', 'Organic'}

    # ================= A. WASTE COLLECTION MANAGEMENT =================
    def add_record(self, rec_id, area, waste_type, quantity, date):
        try:
            quantity = float(quantity)
            self.collection_records.append({
                'record_id': rec_id, 'area': area, 'waste_type': waste_type,
                'quantity': quantity, 'date': date, 'status': 'Collected'
            })
            print(f"✅ Record {rec_id} added successfully.")
        except ValueError:
            print("❌ Error: Quantity must be a valid number.")

    def display_all_records(self):
        if not self.collection_records:
            print("📭 No collection records found.")
            return
        for rec in self.collection_records:
            print(rec)

    def search_records(self, search_term):
        results = [r for r in self.collection_records if search_term in r['record_id'] or search_term.lower() in r['area'].lower()]
        print(f"🔍 Search results for '{search_term}':")
        if results:
            for r in results:
                print(r)
        else:
            print("No matching records found.")

    def update_record(self, rec_id, **kwargs):
        for rec in self.collection_records:
            if rec['record_id'] == rec_id:
                rec.update(kwargs)
                print(f"✅ Record {rec_id} updated.")
                return
        print("❌ Record ID not found.")

    def get_pending_areas(self):
        pending = list(set([r['area'] for r in self.collection_records if r.get('status') == 'Pending']))
        print(f"⏳ Pending areas: {pending if pending else 'None'}")
        return pending

    def get_waste_type_details(self):
        type_wise = {}
        for r in self.collection_records:
            type_wise[r['waste_type']] = type_wise.get(r['waste_type'], 0) + r['quantity']
        print("📊 Waste-Type-Wise Details:")
        for w_type, total in type_wise.items():
            print(f"  {w_type}: {total} kg")

    # ================= B. RECYCLING MANAGEMENT =================
    def add_recycling_record(self, rec_id, area, material, quantity, date):
        try:
            quantity = float(quantity)
            self.recycling_records.append({
                'record_id': rec_id, 'area': area, 'material': material,
                'quantity': quantity, 'date': date, 'status': 'Processed'
            })
            print(f"♻️ Recycling record {rec_id} added.")
        except ValueError:
            print("❌ Error: Quantity must be a valid number.")

    def classify_material(self, material):
        return material in self.valid_materials

    def get_recyclable_quantity(self):
        recyclable = [r for r in self.recycling_records if r['material'] in self.valid_materials]
        total = reduce(lambda acc, r: acc + r['quantity'], recyclable, 0)
        print(f"♻️ Total recyclable waste: {total} kg")
        return total

    def update_recycling_record(self, rec_id, **kwargs):
        for rec in self.recycling_records:
            if rec['record_id'] == rec_id:
                rec.update(kwargs)
                print(f"✅ Recycling record {rec_id} updated.")
                return
        print("❌ Record ID not found.")

    def get_max_waste_area(self):
        if not self.collection_records:
            print("📭 No data available.")
            return None
        area_totals = {}
        for r in self.collection_records:
            area_totals[r['area']] = area_totals.get(r['area'], 0) + r['quantity']
        max_area = max(area_totals, key=area_totals.get)
        print(f"📈 Max waste area: {max_area} ({area_totals[max_area]} kg)")
        return max_area

    def get_recycling_percentage(self):
        total = reduce(lambda acc, r: acc + r['quantity'], self.collection_records, 0)
        if total == 0:
            print("📭 Total waste is zero. Cannot calculate percentage.")
            return 0
        recyclable = reduce(lambda acc, r: acc + r['quantity'],
                            [r for r in self.recycling_records if r['material'] in self.valid_materials], 0)
        pct = (recyclable / total) * 100
        print(f"📊 Recycling Percentage: {pct:.2f}%")
        return pct

    # ================= C. ENVIRONMENTAL ANALYTICS =================
    def get_top_3_areas(self):
        area_waste = {}
        for r in self.collection_records:
            area_waste[r['area']] = area_waste.get(r['area'], 0) + r['quantity']
        top_3 = sorted(area_waste.items(), key=lambda x: x[1], reverse=True)[:3]
        print("🏆 Top 3 Waste-Generating Areas:")
        for i, (area, qty) in enumerate(top_3, 1):
            print(f"  {i}. {area}: {qty} kg")

    def get_total_waste(self):
        total = reduce(lambda acc, r: acc + r['quantity'], self.collection_records, 0)
        print(f"📦 Total Waste Collected: {total} kg")
        return total

    def get_most_common_category(self):
        counts = {}
        for r in self.collection_records:
            counts[r['waste_type']] = counts.get(r['waste_type'], 0) + 1
        common = max(counts, key=lambda x: counts[x])
        print(f"🔥 Most Common Waste Category: {common} ({counts[common]} records)")
        return common

    def get_avg_waste_per_area(self):
        if not self.collection_records:
            print("📭 No records to calculate average.")
            return 0
        unique_areas = set(r['area'] for r in self.collection_records)
        total = reduce(lambda acc, r: acc + r['quantity'], self.collection_records, 0)
        avg = total / len(unique_areas)
        print(f"📐 Average Waste per Area: {avg:.2f} kg")
        return avg

    def get_recyclable_vs_non(self):
        recyclable = reduce(lambda acc, r: acc + r['quantity'] if r['material'] in self.valid_materials else acc,
                            self.recycling_records, 0)
        non_recyclable = reduce(lambda acc, r: acc + r['quantity'] if r['material'] not in self.valid_materials else acc,
                                self.recycling_records, 0)
        print(f"📊 Recyclable: {recyclable} kg | Non-Recyclable: {non_recyclable} kg")
        return {'Recyclable': recyclable, 'Non-Recyclable': non_recyclable}

    def get_low_recycling_areas(self):
        area_totals = {}
        area_recycled = {}
        for r in self.collection_records:
            area_totals[r['area']] = area_totals.get(r['area'], 0) + r['quantity']
        for r in self.recycling_records:
            area_recycled[r['area']] = area_recycled.get(r['area'], 0) + (r['quantity'] if r['material'] in self.valid_materials else 0)
        
        low_rate = []
        for area, total in area_totals.items():
            recycled = area_recycled.get(area, 0)
            rate = (recycled / total) * 100 if total > 0 else 0
            if rate < 30.0:
                low_rate.append((area, f"{rate:.1f}%"))
        print("⚠️ Low Recycling Areas (<30%):")
        for area, rate in low_rate:
            print(f"  {area}: {rate}")
        return low_rate

    # ================= D. REPORTS AND DATA MANAGEMENT =================
    def save_to_csv(self, filepath):
        try:
            with open(filepath, 'w', newline='') as f:
                fieldnames = ['record_id', 'area', 'waste_type', 'quantity', 'date', 'status']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(self.collection_records)
            print(f"💾 Collections saved to {filepath}")
        except IOError as e:
            print(f"❌ CSV Save Error: {e}")

    def save_to_json(self, filepath):
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(self.recycling_records, f, indent=4)
            print(f"💾 Recycling records saved to {filepath}")
        except IOError as e:
            print(f"❌ JSON Save Error: {e}")

    def load_records(self, csv_path, json_path):
        import os
        if os.path.exists(csv_path):
            try:
                with open(csv_path, 'r') as f:
                    self.collection_records = list(csv.DictReader(f))
                print(f"📂 Loaded {len(self.collection_records)} collection records.")
            except Exception as e:
                print(f"❌ CSV Load Error: {e}")
        
        if os.path.exists(json_path):
            try:
                with open(json_path, 'r', encoding='utf-8') as f:
                    self.recycling_records = json.load(f)
                print(f"📂 Loaded {len(self.recycling_records)} recycling records.")
            except Exception as e:
                print(f"❌ JSON Load Error: {e}")

    def generate_area_report(self):
        area_data = {}
        for r in self.collection_records:
            area_data.setdefault(r['area'], []).append(r)
        report = "📋 AREA-WISE WASTE REPORT\n" + "="*30
        for area, records in area_data.items():
            total = sum(r['quantity'] for r in records)
            types = list(set(r['waste_type'] for r in records))
            report += f"\n  Area: {area}\n  Total: {total} kg | Types: {', '.join(types)}"
        print(report)
        return report

    def generate_performance_report(self):
        total = self.get_total_waste()
        pct = self.get_recycling_percentage()
        avg = self.get_avg_waste_per_area()
        top = self.get_top_3_areas()
        
        rating = "EXCELLENT" if pct > 40 else ("MODERATE" if pct > 20 else "NEEDS IMPROVEMENT")
        report = "🌍 ENVIRONMENTAL PERFORMANCE REPORT\n" + "="*35
        report += f"\n  Total Waste: {total} kg\n  Recycling Rate: {pct:.2f}%\n  Avg/Area: {avg:.2f} kg\n  Rating: {rating}"
        print(report)
        return report


def main_menu():
    sys = GreenCitySystem()
    print("\n🌿 Welcome to GreenCity Waste Management System")
    while True:
        print("\n📌 MAIN MENU")
        print("1. Waste Collection Management")
        print("2. Recycling Management")
        print("3. Environmental Analytics")
        print("4. Reports & Data Management")
        print("5. Exit")
        choice = input("Select option: ").strip()

        if choice == '1':
            while True:
                print("\n📦 WASTE COLLECTION")
                print("1. Add Record")
                print("2. Display All")
                print("3. Search by ID/Area")
                print("4. Update Record")
                print("5. Pending Areas")
                print("6. Waste-Type Details")
                print("0. Back")
                sub = input("Select: ").strip()
                if sub == '0': break
                if sub == '1':
                    rid = input("Record ID: ").strip()
                    area = input("Area: ").strip()
                    wt = input("Waste Type: ").strip()
                    qty = input("Quantity (kg): ").strip()
                    date = input("Date (YYYY-MM-DD): ").strip()
                    sys.add_record(rid, area, wt, qty, date)
                elif sub == '2': sys.display_all_records()
                elif sub == '3': sys.search_records(input("Search term: ").strip())
                elif sub == '4':
                    rid = input("Record ID to update: ").strip()
                    field = input("Field to update (status): ").strip()
                    val = input("New value: ").strip()
                    sys.update_record(rid, **{field: val})
                elif sub == '5': sys.get_pending_areas()
                elif sub == '6': sys.get_waste_type_details()
                else: print("❌ Invalid selection.")

        elif choice == '2':
            while True:
                print("\n♻️ RECYCLING MANAGEMENT")
                print("1. Add Recycling Record")
                print("2. Classify Material")
                print("3. Recyclable Quantity")
                print("4. Update Recycling Record")
                print("5. Max Waste Area")
                print("6. Recycling Percentage")
                print("0. Back")
                sub = input("Select: ").strip()
                if sub == '0': break
                if sub == '1':
                    rid = input("Record ID: ").strip()
                    area = input("Area: ").strip()
                    mat = input("Material: ").strip()
                    qty = input("Quantity (kg): ").strip()
                    date = input("Date (YYYY-MM-DD): ").strip()
                    sys.add_recycling_record(rid, area, mat, qty, date)
                elif sub == '2':
                    mat = input("Material to classify: ").strip()
                    print(f"✅ Valid: {sys.classify_material(mat)}")
                elif sub == '3': sys.get_recyclable_quantity()
                elif sub == '4':
                    rid = input("Record ID to update: ").strip()
                    field = input("Field: ").strip()
                    val = input("New value: ").strip()
                    sys.update_recycling_record(rid, **{field: val})
                elif sub == '5': sys.get_max_waste_area()
                elif sub == '6': sys.get_recycling_percentage()
                else: print("❌ Invalid selection.")

        elif choice == '3':
            while True:
                print("\n📈 ENVIRONMENTAL ANALYTICS")
                print("1. Top 3 Waste Areas")
                print("2. Total Waste")
                print("3. Most Common Category")
                print("4. Avg Waste/Area")
                print("5. Recyclable vs Non")
                print("6. Low Recycling Areas")
                print("0. Back")
                sub = input("Select: ").strip()
                if sub == '0': break
                if sub == '1': sys.get_top_3_areas()
                elif sub == '2': sys.get_total_waste()
                elif sub == '3': sys.get_most_common_category()
                elif sub == '4': sys.get_avg_waste_per_area()
                elif sub == '5': sys.get_recyclable_vs_non()
                elif sub == '6': sys.get_low_recycling_areas()
                else: print("❌ Invalid selection.")

        elif choice == '4':
            while True:
                print("\n📄 REPORTS & DATA")
                print("1. Save Collections (CSV)")
                print("2. Save Recycling (JSON)")
                print("3. Load Records")
                print("4. Area Report")
                print("5. Performance Report")
                print("0. Back")
                sub = input("Select: ").strip()
                if sub == '0': break
                if sub == '1': sys.save_to_csv(input("CSV Path: ").strip())
                elif sub == '2': sys.save_to_json(input("JSON Path: ").strip())
                elif sub == '3':
                    csv_p = input("CSV Path: ").strip()
                    json_p = input("JSON Path: ").strip()
                    sys.load_records(csv_p, json_p)
                elif sub == '4': sys.generate_area_report()
                elif sub == '5': sys.generate_performance_report()
                else: print("❌ Invalid selection.")

        elif choice == '5':
            print("👋 Exiting GreenCity System. Goodbye!")
            break
        else:
            print("❌ Invalid main menu selection.")

if __name__ == '__main__':
    main_menu()
