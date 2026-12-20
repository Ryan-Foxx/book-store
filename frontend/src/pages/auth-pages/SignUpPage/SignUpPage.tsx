import React, { useState } from "react";
import { Link } from "react-router-dom";
import {
    HiOutlineUser,
    HiOutlineEnvelope,
    HiOutlineIdentification,
    HiOutlinePhone,
    HiOutlineLockClosed,
} from "react-icons/hi2";

function SignUpPage() {
    // Form state management
    const [formData, setFormData] = useState({
        username: "",
        email: "",
        firstName: "",
        lastName: "",
        phone: "",
        password: "",
    });

    // Handle input change with standard prefix
    const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        const { name, value } = e.target;
        setFormData((prev) => ({
            ...prev,
            [name]: value,
        }));
    };

    // Handle form submission
    const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
        e.preventDefault();
        // Submission logic placeholder
        console.log("Sign up data submitted:", formData);
    };

    return (
        <div className="font-DanaRegular flex min-h-screen w-full items-center justify-center bg-slate-50 p-4 text-slate-800 selection:bg-amber-500/20 selection:text-amber-700 sm:p-6">
            {/* ------------------------------------------------------------------ */}
            {/* Background Soft Glow Blobs (Static, No Animation) */}
            {/* ------------------------------------------------------------------ */}
            <div className="pointer-events-none absolute top-0 left-1/4 h-100 w-100 rounded-full bg-amber-400/15 blur-[120px]" />
            <div className="pointer-events-none absolute right-1/4 bottom-0 h-100 w-100 rounded-full bg-orange-500/10 blur-[120px]" />

            {/* ------------------------------------------------------------------ */}
            {/* Central Signup Card */}
            {/* ------------------------------------------------------------------ */}
            <div className="relative z-10 mx-auto w-full max-w-xl rounded-3xl border border-slate-200/90 bg-white/80 p-6 shadow-[0_20px_50px_rgba(0,0,0,0.06)] backdrop-blur-xl sm:p-10">
                {/* Header Section */}
                <div className="mb-8 border-b border-slate-100 pb-4 text-center sm:text-right">
                    <h1 className="font-MorabbaBold text-2xl font-bold tracking-wide text-slate-900 sm:text-3xl">
                        عضویت در کتابخانه آنلاین
                    </h1>
                    <p className="font-IRANYekanXMedium mt-1.5 text-sm text-slate-500">
                        لطفاً اطلاعات زیر را برای ایجاد حساب کاربری تکمیل کنید.
                    </p>
                </div>

                {/* Signup Form */}
                <form
                    onSubmit={handleSubmit}
                    className="space-y-4 sm:space-y-5"
                >
                    <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 sm:gap-5">
                        {/* 1. Username (Required) */}
                        <div className="space-y-1.5">
                            <label className="font-IRANYekanXMedium block text-xs font-semibold text-slate-700 sm:text-sm">
                                نام کاربری{" "}
                                <span className="text-rose-500">*</span>
                            </label>
                            <div className="relative">
                                <span className="pointer-events-none absolute inset-y-0 right-0 flex items-center pr-3.5 text-slate-400">
                                    <HiOutlineUser className="h-5 w-5" />
                                </span>
                                <input
                                    type="text"
                                    name="username"
                                    value={formData.username}
                                    onChange={handleInputChange}
                                    required
                                    placeholder="مثال: ryan_dev"
                                    className="font-DanaMedium w-full rounded-xl border border-slate-200 bg-white/50 py-3 pr-11 pl-4 text-sm text-slate-900 transition-all placeholder:text-slate-400 focus:border-amber-500 focus:ring-2 focus:ring-amber-500/20 focus:outline-none"
                                />
                            </div>
                        </div>

                        {/* 2. Email Address (Required) */}
                        <div className="space-y-1.5">
                            <label className="font-IRANYekanXMedium block text-xs font-semibold text-slate-700 sm:text-sm">
                                ایمیل <span className="text-rose-500">*</span>
                            </label>
                            <div className="relative">
                                <span className="pointer-events-none absolute inset-y-0 right-0 flex items-center pr-3.5 text-slate-400">
                                    <HiOutlineEnvelope className="h-5 w-5" />
                                </span>
                                <input
                                    type="email"
                                    name="email"
                                    value={formData.email}
                                    onChange={handleInputChange}
                                    required
                                    placeholder="example@site.com"
                                    className="font-DanaMedium ltr w-full rounded-xl border border-slate-200 bg-white/50 py-3 pr-11 pl-4 text-right text-sm text-slate-900 transition-all placeholder:text-slate-400 focus:border-amber-500 focus:ring-2 focus:ring-amber-500/20 focus:outline-none"
                                />
                            </div>
                        </div>
                    </div>

                    <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 sm:gap-5">
                        {/* 3. First Name (Optional) */}
                        <div className="space-y-1.5">
                            <label className="font-IRANYekanXMedium block text-xs font-semibold text-slate-700 sm:text-sm">
                                نام{" "}
                                <span className="text-xs font-normal text-slate-400">
                                    (اختیاری)
                                </span>
                            </label>
                            <div className="relative">
                                <span className="pointer-events-none absolute inset-y-0 right-0 flex items-center pr-3.5 text-slate-400">
                                    <HiOutlineIdentification className="h-5 w-5" />
                                </span>
                                <input
                                    type="text"
                                    name="firstName"
                                    value={formData.firstName}
                                    onChange={handleInputChange}
                                    placeholder="مثال: رایان"
                                    className="font-DanaMedium w-full rounded-xl border border-slate-200 bg-white/50 py-3 pr-11 pl-4 text-sm text-slate-900 transition-all placeholder:text-slate-400 focus:border-amber-500 focus:ring-2 focus:ring-amber-500/20 focus:outline-none"
                                />
                            </div>
                        </div>

                        {/* 4. Last Name (Optional) */}
                        <div className="space-y-1.5">
                            <label className="font-IRANYekanXMedium block text-xs font-semibold text-slate-700 sm:text-sm">
                                نام خانوادگی{" "}
                                <span className="text-xs font-normal text-slate-400">
                                    (اختیاری)
                                </span>
                            </label>
                            <div className="relative">
                                <span className="pointer-events-none absolute inset-y-0 right-0 flex items-center pr-3.5 text-slate-400">
                                    <HiOutlineIdentification className="h-5 w-5" />
                                </span>
                                <input
                                    type="text"
                                    name="lastName"
                                    value={formData.lastName}
                                    onChange={handleInputChange}
                                    placeholder="مثال: ناصری"
                                    className="font-DanaMedium w-full rounded-xl border border-slate-200 bg-white/50 py-3 pr-11 pl-4 text-sm text-slate-900 transition-all placeholder:text-slate-400 focus:border-amber-500 focus:ring-2 focus:ring-amber-500/20 focus:outline-none"
                                />
                            </div>
                        </div>
                    </div>

                    <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 sm:gap-5">
                        {/* 5. Phone Number (Required) */}
                        <div className="space-y-1.5">
                            <label className="font-IRANYekanXMedium block text-xs font-semibold text-slate-700 sm:text-sm">
                                شماره تماس{" "}
                                <span className="text-rose-500">*</span>
                            </label>
                            <div className="relative">
                                <span className="pointer-events-none absolute inset-y-0 right-0 flex items-center pr-3.5 text-slate-400">
                                    <HiOutlinePhone className="h-5 w-5" />
                                </span>
                                <input
                                    type="tel"
                                    name="phone"
                                    value={formData.phone}
                                    onChange={handleInputChange}
                                    required
                                    placeholder="09123456789"
                                    className="font-DanaMedium ltr w-full rounded-xl border border-slate-200 bg-white/50 py-3 pr-11 pl-4 text-right text-sm text-slate-900 transition-all placeholder:text-slate-400 focus:border-amber-500 focus:ring-2 focus:ring-amber-500/20 focus:outline-none"
                                />
                            </div>
                        </div>

                        {/* 6. Password (Required) */}
                        <div className="space-y-1.5">
                            <label className="font-IRANYekanXMedium block text-xs font-semibold text-slate-700 sm:text-sm">
                                رمز عبور{" "}
                                <span className="text-rose-500">*</span>
                            </label>
                            <div className="relative">
                                <span className="pointer-events-none absolute inset-y-0 right-0 flex items-center pr-3.5 text-slate-400">
                                    <HiOutlineLockClosed className="h-5 w-5" />
                                </span>
                                <input
                                    type="password"
                                    name="password"
                                    value={formData.password}
                                    onChange={handleInputChange}
                                    required
                                    placeholder="••••••••"
                                    className="font-DanaMedium w-full rounded-xl border border-slate-200 bg-white/50 py-3 pr-11 pl-4 text-sm text-slate-900 transition-all placeholder:text-slate-400 focus:border-amber-500 focus:ring-2 focus:ring-amber-500/20 focus:outline-none"
                                />
                            </div>
                        </div>
                    </div>

                    {/* Submit Button */}
                    <div className="pt-4">
                        <button
                            type="submit"
                            className="font-IRANYekanXMedium w-full rounded-xl bg-linear-to-r from-amber-500 to-orange-600 py-4 text-sm font-bold text-white shadow-lg shadow-amber-500/20 transition-all hover:opacity-95 hover:shadow-amber-500/30 active:scale-[0.99] sm:text-base"
                        >
                            ثبت‌نام و ایجاد حساب کاربری
                        </button>
                    </div>
                </form>

                {/* Footer Link / Info */}
                <div className="font-IRANYekanXMedium mt-6 border-t border-slate-100 pt-6 text-center text-xs text-slate-500 sm:text-sm">
                    <span>حساب کاربری دارید؟ </span>
                    <Link
                        to="/auth/login"
                        className="font-semibold text-amber-600 transition-colors hover:text-amber-700"
                    >
                        وارد شوید
                    </Link>
                </div>
            </div>
        </div>
    );
}
export default SignUpPage;
