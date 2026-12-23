import csv
import json
from functools import reduce

# =============================================================================
# GREENCITY - WASTE MANAGEMENT & RECYCLING MONITORING SYSTEM
# Built using: Functions, Classes, Data Structures, File I/O, Functional Programming
# =============================================================================

class GreenCitySystem:
    def __init__(self):
        # Data structures: Lists of dictionaries for records
        self.collection_records = []
        self.recycling_records = []
        # Sets for classification (Topic 3)
        self.valid_materials = {'Plastic', 'Paper', 'Metal', 'Glass', 'Organic'}

    # ========================================================================
    # A. WASTE COLLECTION MANAGEMENT
    # ========================================================================
    
    def add_collection_record(self, rec_id, area, waste_type, quantity, date):
        """1. Add collection records with Record ID, Area Name, Waste Type, Quantity, and Date."""
        try:
            quantity = float(quantity)
            record = {
                'record_id': rec_id,
                'area': area,
                'waste_type': waste_type,
                'quantity': quantity,
                'date': date,
                'status': 'Collected'
            }
            self.collection_records.append(record)
            print(f"[A.1] Record {rec_id} added successfully.")
        except ValueError:
            print("[A.1] Error: Quantity must be a number.")

    def display_all_collection_records(self):
        """2. Display all collection records."""
        if not self.collection_records:
            print("[A.2] No collection records found.")
            return
        for rec in self.collection_records:
            print(rec)

    def search_records(self, search_value):
        """3. Search records by ID or area."""
        results = [rec for rec in self.collection_records if search_value in rec['record_id'] or search_value.lower() in rec['area'].lower()]
        print(f"[A.3] Search results for '{search_value}':")
        for rec in results:
            print(rec)

    def update_collection_details(self, rec_id, **kwargs):
        """4. Update collection details."""
        for rec in self.collection_records:
            if rec['record_id'] == rec_id:
                # Use dict.update() to modify existing record
                rec.update(kwargs)
                print(f"[A.4] Record {rec_id} updated.")
                return
        print("[A.4] Record ID not found.")

    def identify_pending_areas(self):
        """5. Identify areas with pending waste collection."""
        # Using a generator expression to yield areas not marked as collected recently
        # For simplicity, we track status. If status is 'Pending', it's pending.
        pending = [rec['area'] for rec in self.collection_records if rec.get('status') == 'Pending']
        unique_pending = list(set(pending))  # Remove duplicates using set
        print(f"[A.5] Pending areas: {unique_pending}")
        return unique_pending

    def display_waste_type_wise_details(self):
        """6. Display waste-type-wise collection details."""
        # Group by waste_type and sum quantities
        type_wise = {}
        for rec in self.collection_records:
            w_type = rec['waste_type']
            type_wise[w_type] = type_wise.get(w_type, 0) + rec['quantity']
        print("[A.6] Waste-Type-Wise Details:")
        for w_type, total in type_wise.items():
            print(f"  {w_type}: {total} kg")

    # ========================================================================
    # B. RECYCLING MANAGEMENT
    # ========================================================================

    def record_recyclable_materials(self, rec_id, area, material, quantity, date):
        """1. Record recyclable materials."""
        if float(quantity) < 0:
            print("[B.1] Error: Quantity cannot be negative.")
            return
        record = {
            'record_id': rec_id,
            'area': area,
            'material': material,
            'quantity': float(quantity),
            'date': date,
            'status': 'Processed'
        }
        self.recycling_records.append(record)
        print(f"[B.1] Recycling record {rec_id} added.")

    def classify_waste(self, material):
        """2. Classify waste as Plastic, Paper, Metal, Glass, or Organic."""
        return material in self.valid_materials

    def calculate_recyclable_waste_quantity(self):
        """3. Calculate recyclable waste quantity."""
        # Using filter and map for functional approach
        recyclable = list(filter(lambda r: r['material'] in self.valid_materials, self.recycling_records))
        total = reduce(lambda acc, r: acc + r['quantity'], recyclable, 0)
        print(f"[B.3] Total recyclable waste: {total} kg")
        return total

    def update_recycling_records(self, rec_id, **kwargs):
        """4. Update recycling records."""
        for rec in self.recycling_records:
            if rec['record_id'] == rec_id:
                rec.update(kwargs)
                print(f"[B.4] Recycling record {rec_id} updated.")
                return
        print("[B.4] Record ID not found.")

    def identify_maximum_waste_area(self):
        """5. Identify areas generating maximum waste."""
        if not self.collection_records:
            print("[B.5] No data available.")
            return None
        # Group by area, sum quantity, find max
        area_totals = {}
        for rec in self.collection_records:
            area_totals[rec['area']] = area_totals.get(rec['area'], 0) + rec['quantity']
        max_area = max(area_totals, key=area_totals.get)
        print(f"[B.5] Area generating maximum waste: {max_area} ({area_totals[max_area]} kg)")
        return max_area

    def calculate_recycling_percentage(self):
        """6. Calculate recycling percentage."""
        total_waste = reduce(lambda acc, r: acc + r['quantity'], self.collection_records, 0)
        if total_waste == 0:
            print("[B.6] Total waste is zero. Cannot calculate percentage.")
            return 0
        recyclable_qty = reduce(lambda acc, r: acc + r['quantity'], 
                                [r for r in self.recycling_records if r['material'] in self.valid_materials], 0)
        percentage = (recyclable_qty / total_waste) * 100
        print(f"[B.6] Recycling Percentage: {percentage:.2f}%")
        return percentage

    # ========================================================================
    # C. ENVIRONMENTAL ANALYTICS
    # ========================================================================

    def display_top_3_waste_areas(self):
        """1. Display the top 3 waste-generating areas."""
        area_waste = {}
        for rec in self.collection_records:
            area_waste[rec['area']] = area_waste.get(rec['area'], 0) + rec['quantity']
        # Sort and slice using list comprehension
        top_3 = sorted(area_waste.items(), key=lambda x: x[1], reverse=True)[:3]
        print("[C.1] Top 3 Waste-Generating Areas:")
        for i, (area, qty) in enumerate(top_3, 1):
            print(f"  {i}. {area}: {qty} kg")

    def calculate_total_waste_collected(self):
        """2. Calculate total waste collected."""
        total = reduce(lambda acc, r: acc + r['quantity'], self.collection_records, 0)
        print(f"[C.2] Total Waste Collected: {total} kg")
        return total

    def identify_most_common_waste_category(self):
        """3. Identify the most common waste category."""
        # Use dictionary to count frequencies
        counts = {}
        for rec in self.collection_records:
            counts[rec['waste_type']] = counts.get(rec['waste_type'], 0) + 1
        # Find max using lambda
        common = max(counts, key=lambda x: counts[x])
        print(f"[C.3] Most Common Waste Category: {common} ({counts[common]} records)")
        return common

    def calculate_average_waste_per_area(self):
        """4. Calculate average waste generated per area."""
        if not self.collection_records:
            print("[C.4] No records to calculate average.")
            return 0
        unique_areas = set(rec['area'] for rec in self.collection_records)
        total = self.calculate_total_waste_collected()
        avg = total / len(unique_areas)
        print(f"[C.4] Average Waste per Area: {avg:.2f} kg")
        return avg

    def display_recyclable_vs_non_recyclable(self):
        """5. Display recyclable versus non-recyclable waste."""
        recyclable = reduce(lambda acc, r: acc + r['quantity'] if r['material'] in self.valid_materials else acc, 
                            self.recycling_records, 0)
        non_recyclable = reduce(lambda acc, r: acc + r['quantity'] if r['material'] not in self.valid_materials else acc, 
                                self.recycling_records, 0)
        print(f"[C.5] Recyclable: {recyclable} kg | Non-Recyclable: {non_recyclable} kg")
        return {'Recyclable': recyclable, 'Non-Recyclable': non_recyclable}

    def identify_low_recycling_areas(self):
        """6. Identify areas with low recycling rates."""
        # Calculate per-area total waste and recycling
        area_totals = {}
        area_recycled = {}
        for rec in self.collection_records:
            area_totals[rec['area']] = area_totals.get(rec['area'], 0) + rec['quantity']
        for rec in self.recycling_records:
            area_recycled[rec['area']] = area_recycled.get(rec['area'], 0) + (rec['quantity'] if rec['material'] in self.valid_materials else 0)
        
        # Filter areas with < 30% recycling rate using list comprehension
        low_rate_areas = []
        for area, total in area_totals.items():
            recycled = area_recycled.get(area, 0)
            rate = (recycled / total) * 100 if total > 0 else 0
            if rate < 30.0:
                low_rate_areas.append((area, f"{rate:.1f}%"))
        print("[C.6] Low Recycling Areas (<30%):")
        for area, rate in low_rate_areas:
            print(f"  {area}: {rate}")
        return low_rate_areas

    # ========================================================================
    # D. REPORTS AND DATA MANAGEMENT
    # ========================================================================

    def save_collections_to_csv(self, filepath):
        """1. Save collection records in CSV."""
        try:
            with open(filepath, 'w', newline='') as file:
                # Extract fieldnames dynamically
                fieldnames = ['record_id', 'area', 'waste_type', 'quantity', 'date', 'status']
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(self.collection_records)
            print(f"[D.1] Collections saved to {filepath}")
        except IOError as e:
            print(f"[D.1] Error saving CSV: {e}")

    def store_recycling_in_json(self, filepath):
        """2. Store recycling transactions in JSON."""
        try:
            with open(filepath, 'w', encoding='utf-8') as file:
                json.dump(self.recycling_records, file, indent=4)
            print(f"[D.2] Recycling records saved to {filepath}")
        except IOError as e:
            print(f"[D.2] Error saving JSON: {e}")

    def load_previous_records(self, csv_path, json_path):
        """3. Load previous records."""
        # Load CSV
        if os.path.exists(csv_path) if __import__('os').path.exists(csv_path) else False:
            try:
                with open(csv_path, 'r') as file:
                    reader = csv.DictReader(file)
                    self.collection_records = list(reader)
                print(f"[D.3] Loaded {len(self.collection_records)} collection records from CSV.")
            except Exception as e:
                print(f"[D.3] CSV Error: {e}")
        
        # Load JSON
        import os
        if os.path.exists(json_path):
            try:
                with open(json_path, 'r', encoding='utf-8') as file:
                    self.recycling_records = json.load(file)
                print(f"[D.3] Loaded {len(self.recycling_records)} recycling records from JSON.")
            except Exception as e:
                print(f"[D.3] JSON Error: {e}")

    def generate_area_wise_report(self):
        """4. Generate area-wise waste reports."""
        area_data = {}
        for rec in self.collection_records:
            area_data.setdefault(rec['area'], []).append(rec)
        
        report = "[D.4] AREA-WISE WASTE REPORT\n" + "="*30
        for area, records in area_data.items():
            total = sum(r['quantity'] for r in records)
            types = list(set(r['waste_type'] for r in records))
            report += f"\n  Area: {area}\n  Total Waste: {total} kg\n  Waste Types: {', '.join(types)}"
        print(report)
        return report

    def generate_environmental_performance_report(self):
        """5. Generate an environmental performance report."""
        total = self.calculate_total_waste_collected()
        recycling_pct = self.calculate_recycling_percentage()
        avg = self.calculate_average_waste_per_area()
        top_areas = self.display_top_3_waste_areas()
        
        report = "[D.5] ENVIRONMENTAL PERFORMANCE REPORT\n" + "="*35
        report += f"\n  Total Waste: {total} kg\n"
        report += f"  Recycling Rate: {recycling_pct:.2f}%\n"
        report += f"  Avg Waste/Area: {avg:.2f} kg\n"
        report += "\n  Performance Rating: "
        if recycling_pct > 40:
            report += "EXCELLENT"
        elif recycling_pct > 20:
            report += "MODERATE"
        else:
            report += "NEEDS IMPROVEMENT"
        print(report)
        return report

# =============================================================================
# USAGE & TESTING (Demonstrates all sections)
# =============================================================================
if __name__ == '__main__':
    system = GreenCitySystem()

    # --- DEMONSTRATION ---
    print("=== POPULATING DATA ===")
    system.add_collection_record('W001', 'Central Park', 'Organic', 150, '2024-01-10')
    system.add_collection_record('W002', 'North District', 'Plastic', 80, '2024-01-12')
    system.add_collection_record('W003', 'Central Park', 'Paper', 60, '2024-01-15')
    system.add_collection_record('W004', 'East Side', 'Metal', 200, '2024-01-18')
    system.add_collection_record('W005', 'East Side', 'Plastic', 90, '2024-01-20')

    system.record_recyclable_materials('R001', 'Central Park', 'Plastic', 30, '2024-01-11')
    system.record_recyclable_materials('R002', 'North District', 'Paper', 25, '2024-01-13')
    system.record_recyclable_materials('R003', 'East Side', 'Metal', 100, '2024-01-19')

    print("\n=== A. WASTE COLLECTION MANAGEMENT ===")
    system.display_all_collection_records()
    system.search_records('Park')
    system.update_collection_details('W001', status='Collected')
    system.identify_pending_areas()
    system.display_waste_type_wise_details()

    print("\n=== B. RECYCLING MANAGEMENT ===")
    print(f"[B.2] Classifies 'Glass': {system.classify_waste('Glass')}")
    system.calculate_recyclable_waste_quantity()
    system.identify_maximum_waste_area()
    system.calculate_recycling_percentage()

    print("\n=== C. ENVIRONMENTAL ANALYTICS ===")
    system.display_top_3_waste_areas()
    system.calculate_total_waste_collected()
    system.identify_most_common_waste_category()
    system.calculate_average_waste_per_area()
    system.display_recyclable_vs_non_recyclable()
    system.identify_low_recycling_areas()

    print("\n=== D. REPORTS AND DATA MANAGEMENT ===")
    system.save_collections_to_csv('collections.csv')
    system.store_recycling_in_json('recycling.json')
    system.generate_area_wise_report()
    system.generate_environmental_performance_report()
